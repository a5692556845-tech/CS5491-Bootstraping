"""Exact rational lower-bound certificates for the assignment placements.

Generation uses HiGHS LP dual multipliers. Verification NEVER calls a solver:
it checks dual feasibility with fractions.Fraction, reconstructs the original
physical DAG with the handout scorer, and sums the published decimal costs in
integer units of 0.0001 ms. Model soundness is explained in PROOF_zh.html.
This certifies the assignment's decimal cost model, not measured CKKS runtime.
"""
from __future__ import annotations
import argparse
import csv
from fractions import Fraction as F
import hashlib
import html
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_array
import optimized_solver as opt
import reference_solver as ref
import dag_builder as db

ROOT = Path(__file__).resolve().parent
SCALE = 10000


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def decimal_cost_units(value):
    scaled = float(value) * SCALE
    integer = round(scaled)
    if abs(scaled-integer) > 1e-4:
        raise ValueError("Cost does not lie on the published four-decimal grid")
    return integer


def model_data(block, level):
    nodes, edges = ref.get_graph(block)
    m, table, outgoing, sources = opt.build_model(nodes, edges, level)
    slopes, base, costs = {}, {}, [0]*len(m.c)
    for u, op, d, _ in nodes:
        values = [decimal_cost_units(table[op](k)) for k in range(d, 15)]
        slope = values[1]-values[0] if len(values)>1 else 0
        assert all(v == values[0]+i*slope for i,v in enumerate(values)), op
        slopes[u] = slope
        base[u] = decimal_cost_units(table[op](level if u in sources else d))
    for key, j in m.index.items():
        if key[0] == "x":
            costs[j] = slopes[key[1]]
        else:
            kind, u = key
            ct = outgoing[u][0]
            costs[j] = decimal_cost_units(table["Bootstrap1" if kind == "b1" else "Bootstrap2"](0)) * (ct if kind == "b1" else ct//2)
        assert abs(m.c[j]-costs[j]/SCALE)<1e-7
    constant = sum(base.values())
    assert abs(m.constant-constant/SCALE)<1e-7
    assert all(lo == 0 and hi == 1 for lo,hi in zip(m.lo,m.hi))
    assert all(int(v) == v for v in m.values+m.rhs)
    data = dict(c=costs, constant=constant, rows=m.rows, cols=m.cols,
                values=[int(v) for v in m.values], rhs=[int(v) for v in m.rhs],
                variable_keys=list(m.index), bounds=[0,1], block=block, l_init=level)
    fingerprint = hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return nodes, edges, m, data, fingerprint


def exact_placement_units(nodes, edges, placement, level):
    score = ref.verify_placement(nodes, edges, placement["nodes"], placement["edges"],
                                 placement["chains"], level)
    incoming_ct = {v:ct for _,v,ct in placement["edges"]}
    total = 0
    for u,op,d,_ in placement["nodes"]:
        assert isinstance(d,int)
        lin, lout = score["l_in"][u], score["l_out"][u]
        assert int(lin)==lin and int(lout)==lout
        factor = incoming_ct[u] if op=="Bootstrap1" else incoming_ct[u]//2 if op=="Bootstrap2" else 1
        total += decimal_cost_units(db.LATENCY[op](lin))*factor
    assert abs(score["latency"]-total/SCALE)<1e-5
    return total


def dual_bound(data, y, z):
    assert len(y)==len(data["rhs"]) and len(z)==len(data["c"])
    assert all(v<=0 for v in y+z), "Dual multipliers have the wrong sign"
    aty = [F(0) for _ in data["c"]]
    for row,col,value in zip(data["rows"],data["cols"],data["values"]):
        aty[col] += value*y[row]
    assert all(a+u<=c for a,u,c in zip(aty,z,data["c"])), "Dual inequalities violated"
    return F(data["constant"])+sum(b*v for b,v in zip(data["rhs"],y))+sum(z)


def generate(block, level):
    nodes,edges,m,data,fingerprint = model_data(block,level)
    path = ROOT/"placements"/f"{block}_L{level:02}.json"
    upper = exact_placement_units(nodes,edges,json.loads(path.read_text()),level)
    a = coo_array((data["values"],(data["rows"],data["cols"])),shape=(len(data["rhs"]),len(data["c"]))).tocsc()
    lp = linprog(np.asarray(data["c"],dtype=float),A_ub=a,b_ub=data["rhs"],bounds=(0,1),method="highs")
    if not lp.success:
        raise RuntimeError(lp.message)
    for denominator in (1000,10000,100000,1000000):
        y = [min(F(float(v)).limit_denominator(denominator),F(0)) for v in lp.ineqlin.marginals]
        aty = [F(0) for _ in data["c"]]
        for row,col,value in zip(data["rows"],data["cols"],data["values"]):
            aty[col] += value*y[row]
        # Repair upper-bound multipliers exactly, so rounding can never create
        # an invalid lower bound. z is the largest feasible nonpositive value.
        z = [min(F(0),F(c)-v) for c,v in zip(data["c"],aty)]
        lower = dual_bound(data,y,z)
        if lower<=upper and math.ceil(lower)==upper:
            break
    else:
        raise RuntimeError(f"Exact lower bound did not close: {block} L={level}: {lower} vs {upper}")
    return dict(block=block,l_init=level,scale=SCALE,unit="0.0001 ms",model_sha256=fingerprint,
                placement_sha256=sha(path),upper_bound_units=upper,
                raw_dual_lower_bound_units=str(lower),integer_grid_lower_bound_units=math.ceil(lower),
                y={str(i):str(v) for i,v in enumerate(y) if v},
                z={str(i):str(v) for i,v in enumerate(z) if v},
                source_sha256={p:sha(ROOT/p) for p in ("dag_builder.py","reference_solver.py","optimized_solver.py","prove_optimality.py")})


def verify(certificate):
    block,k = certificate["block"],certificate["l_init"]
    nodes,edges,m,data,fingerprint = model_data(block,k)
    assert certificate["scale"]==SCALE and certificate["model_sha256"]==fingerprint
    for file,digest in certificate["source_sha256"].items():
        assert sha(ROOT/file)==digest, file
    path=ROOT/"placements"/f"{block}_L{k:02}.json"
    assert sha(path)==certificate["placement_sha256"]
    upper=exact_placement_units(nodes,edges,json.loads(path.read_text()),k)
    y,z=[F(0) for _ in data["rhs"]],[F(0) for _ in data["c"]]
    for i,v in certificate["y"].items():
        y[int(i)]=F(v)
    for i,v in certificate["z"].items():
        z[int(i)]=F(v)
    lower=dual_bound(data,y,z)
    assert str(lower)==certificate["raw_dual_lower_bound_units"]
    assert lower<=upper
    assert math.ceil(lower)==upper==certificate["upper_bound_units"]==certificate["integer_grid_lower_bound_units"]
    return dict(block=block,l_init=k,mandatory=block!="combined",placement_upper_ms=upper/SCALE,
                raw_dual_lower_ms=float(lower/SCALE),grid_lower_ms=math.ceil(lower)/SCALE,
                rational_gap_units=str(F(upper)-lower),exact_dual_equality=lower==upper,
                optimality_proved=True,nonzero_duals=len(certificate["y"])+len(certificate["z"]))


def write_explanation(rows):
    body="".join(f"<tr><td>{r['block']}</td><td>{r['l_init']}</td><td>{r['placement_upper_ms']:.4f}</td><td>{r['raw_dual_lower_ms']:.4f}</td><td>{r['exact_dual_equality']}</td><td>PASS</td></tr>" for r in rows)
    text=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>CS5491 最优性证明</title>
<style>body{{font:17px/1.75 "Microsoft YaHei",sans-serif;max-width:1000px;margin:40px auto;padding:0 25px;color:#20333f}}h1{{font-size:29px}}h2{{font-size:23px}}table{{width:100%;border-collapse:collapse;font-size:15px}}td,th{{padding:7px;border-bottom:1px solid #ccd6dd;text-align:left}}th{{background:#edf3f6}}pre{{background:#edf3f6;padding:15px;overflow:auto}}a{{color:#007d91}}.box{{padding:18px;background:#e9f4ef;border-left:4px solid #167e60}}</style>
<h1>是否已经找到课程目标的最优放置？</h1>
<p class="box">对题目给定的成本表、图、共享规则及层级约束，30 个必做实例和 15 个选做连接图实例均有合法放置和匹配的下界。本次额外导出了可用精确分数运算检查的 LP 对偶证书。它证明的是课程的预估延迟模型，最优方案未必唯一。</p>
<h2>1. “找到更好方案”与“证明最优”不同</h2>
<p>合法放置 P 的延迟 U=f(P) 是最优值 F* 的上界：F*≤U。它比官方 baseline 小，只能证明有所改善。还需要一个对所有合法方案成立的下界 L≤F*。当 L=U 时，L≤F*≤U 迫使 F*=U。这一步排除了所有成本更小的方案。</p>
<h2>2. 放置方案在哪里？</h2>
<p>placements/ 中有 45 个完整 JSON：原始及插入节点、连边、每条原边的 chain、实际输入/输出层级、共享 Bootstrap 决策。检查器重新调用官方评分器，不相信文件中自报的 latency_ms。例如 <a href="placements/mlp_L00.json">MLP，输入 0</a> 在 Conj_X_mlp 后共享 B1、Add_res_mlp 后共享 B2，并包含所有所需 Modswitch。成本为 26069.9524 ms；对应 <a href="certificates/mlp_L00.json">精确下界证书</a> 达到同一个值。</p>
<h2>3. 下界为何约束课程原问题？</h2>
<p>首先把任意合法方案的各路输入用免费 Modswitch 对齐为算子的真实输入层级；这不改变成本，且仍属于六种允许链。如果同一生产者同时有 B1、B2，可保留 B1 并免费向下切换来替代 B2，成本只会降低。因此该规约保留至少一个全局最优方案。</p>
<p>令 x(u,k) 表示算子输入层级至少为 k。固定输入和最低层级，逐层递减；每条原边满足：</p>
<pre>x(v,k) ≤ x(u,k+d(u)) + b1(u) + I[k≤13] b2(u)</pre>
<p>原始输出若足够就走原始路径；否则只能由所选且容量足够的 Bootstrap 提供。Bootstrap 按生产者共享计费，普通算子用题目给定仿射函数计费。这使每个规约后的合法方案对应到 LP 的可行点，成本相同。再允许变量取 0..1 的分数扩大可行集合，LP 最低成本必不高于课程原问题最低成本。此处没有额外要求模块输出层级。</p>
<h2>4. 精确对偶证书怎么检查？</h2>
<p>以 0.0001 ms 为一单位，题目给定有效区间内的成本全部为整数单位。代码逐算子、逐有效层级检查该小数网格及仿射关系。LP 写为 min C+cᵀx，约束 Ax≤b、0≤x≤1。证书给出有理数 y≤0、z≤0，并检查：</p>
<pre>Aᵀy + z ≤ c
L = C + bᵀy + 1ᵀz</pre>
<p>对任意 LP 可行点，由符号和不等式可直接推得 cᵀx≥yᵀAx+zᵀx≥bᵀy+1ᵀz，所以 L 是有效下界。检查器使用 Python Fraction 逐项作精确有理数运算，不依赖 gap=0，也不重新调用优化器。若原始对偶下界与 U 差不足一个成本单位，还可利用所有合法方案成本均为整数单位取向上整；本次是否需要这一步在表中逐项显示。</p>
<p>注意：证书检查保证编码后的下界。它与原题的联系依赖前述建模论证，不能省略。此前还用允许同一生产者同时 B1/B2 的独立离散建模核对过所有 45 个最优值；两种建模使用同一 HiGHS 引擎，不能称为两个独立求解器。</p>
<h2>5. 本次精确复核结果</h2>
<p>共 {len(rows)} 个实例；合法方案与整数网格下界全部重合，其中原始有理数对偶界直接与方案成本严格相等的有 {sum(r['exact_dual_equality'] for r in rows)} 个。这里的严格相等是 Fraction 的精确比较。成本按题目印出的十进制小数解释；真实密文执行时间和任意其他图不在本结论范围内。</p>
<table><tr><th>模块</th><th>输入层级</th><th>合法方案 ms</th><th>原始对偶界 ms</th><th>精确相等</th><th>验证</th></tr>{body}</table>
<h2>6. 如何复现检查？</h2>
<pre>python -m pip install -r requirements.txt
python prove_optimality.py --verify-only</pre>
<p>上面的命令只重建约束、验证显式方案和检查精确对偶不等式，不调用 linprog 或 MILP 求解。重新生成证书可运行 python prove_optimality.py。汇总见 <a href="optimality_summary.csv">optimality_summary.csv</a>，所有下界系数在 certificates/，所有上界方案在 placements/。</p>
<p>因此，“已经最优”是指给定实例在题目数学模型中的全局最优值已被上下界夹定，并非声称一个唯一放置或所有真实 FHE 场景的绝对最优。后续算法仍可改善计算时间或扩展规模，但不能在这些完全相同的实例和规则下得到更低目标值。</p></html>'''
    (ROOT/"PROOF_zh.html").write_text(text,encoding="utf-8")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--verify-only",action="store_true")
    args=p.parse_args()
    directory=ROOT/"certificates"
    if not args.verify_only:
        directory.mkdir(exist_ok=True)
    rows=[]
    for block in ("mlp","attn","combined"):
        for k in range(15):
            path=directory/f"{block}_L{k:02}.json"
            cert=json.loads(path.read_text()) if args.verify_only else generate(block,k)
            row=verify(cert)
            rows.append(row)
            if not args.verify_only:
                path.write_text(json.dumps(cert,indent=2),encoding="utf-8")
        print(block,"15/15 exact optimality checks PASS",flush=True)
    if not args.verify_only:
        with (ROOT/"optimality_summary.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,list(rows[0])); w.writeheader(); w.writerows(rows)
        write_explanation(rows)
        (ROOT/"proof_validation.json").write_text(json.dumps(dict(instances=len(rows),mandatory_instances=30,
            optional_instances=15,all_verified=True,exact_dual_equalities=sum(r["exact_dual_equality"] for r in rows),
            solver_needed_for_verification=False,unit="0.0001 ms",source_sha256=cert["source_sha256"]),indent=2),encoding="utf-8")
    print("ALL",len(rows),"PASS; exact raw dual equalities:",sum(r["exact_dual_equality"] for r in rows),flush=True)


if __name__=="__main__":
    main()
