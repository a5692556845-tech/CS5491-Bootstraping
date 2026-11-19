"""Regenerate charts, full placed DAGs, data appendices and the Chinese report."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.path import Path as MplPath

import dag_builder as db
import solver

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
DATA = ROOT / "results"
INK, BLUE, ORANGE = "#183044", "#087F8C", "#DF7C36"


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def solution(block, level):
    return json.loads((DATA / f"{block}_L{level:02}.json").read_text(encoding="utf-8"))


def latency_plot(rows):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.labelcolor": INK, "text.color": INK})
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.4))
    for ax, block, title in zip(axes, ["mlp", "attn", "combined"], ["MLP", "Attention", "Connected (optional)"]):
        data = [r for r in rows if r["block"] == block]
        x = [int(r["l_init"]) for r in data]
        ax.plot(x, [float(r["baseline_ms"]) / 1000 for r in data], "--", c=ORANGE, lw=2, label="Baseline")
        ax.plot(x, [float(r["latency_ms"]) / 1000 for r in data], "o-", c=BLUE, lw=2, ms=4, label="MILP optimum")
        ax.set(title=title, xlabel="Input level $L_{init}$", ylabel="Estimated latency (s)", xticks=[0, 3, 6, 9, 12, 14])
        ax.grid(axis="y", alpha=0.18)
        ax.legend(frameon=False, fontsize=9, loc="upper right")
    fig.suptitle("Shared bootstrapping placement | all solver gaps = 0", fontsize=17, x=0.035, ha="left")
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    for ext in ("png", "svg"):
        fig.savefig(FIG / f"latency_comparison.{ext}", dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_dag(s):
    """Layered DAG with dedicated outer lanes for long residual edges.

    Vector SVG remains legible when zoomed; PNG is a convenient preview.
    Every edge carries an explicit #ct / L label, including shared prefixes.
    """
    nodes, edges = s["nodes"], s["edges"]
    topo, _, pred = db._topological_order(nodes, edges)
    layer = {}
    for n in topo:
        layer[n] = 0 if not pred[n] else 1 + max(layer[p] for p in pred[n])
    by_layer = {}
    for n in topo:
        by_layer.setdefault(layer[n], []).append(n)
    max_cols = max(map(len, by_layer.values()))
    step_x, step_y, bw, bh = 480, 140, 410, 88
    pos = {}
    for lev, names in by_layer.items():
        for j, n in enumerate(names):
            pos[n] = ((j - (len(names) - 1) / 2) * step_x, lev * step_y)
    long_edges = [(u, v, ct) for u, v, ct in edges if layer[v] > layer[u] + 1]
    lane_ends, lanes = [], {}
    for u, v, ct in sorted(long_edges, key=lambda e: (layer[e[0]], layer[e[1]])):
        lane = next((i for i, end in enumerate(lane_ends) if end < layer[u]), len(lane_ends))
        if lane == len(lane_ends):
            lane_ends.append(layer[v])
        else:
            lane_ends[lane] = layer[v]
        lanes[(u, v)] = lane
    left = -(max_cols - 1) * step_x / 2 - bw / 2 - 45
    right_node = (max_cols - 1) * step_x / 2 + bw / 2
    right = right_node + 115 + 95 * len(lane_ends)
    height = (max(layer.values()) + 1) * step_y + 190
    width = right - left
    fig, ax = plt.subplots(figsize=(width / 105, height / 105))
    ax.set(xlim=(left, right), ylim=(height - 120, -220))
    ax.axis("off")
    title = f"{s['block'].upper()} | L_init={s['l_init']} | optimal placement"
    ax.text(left, -180, title, fontsize=19, fontweight="bold", color=INK)
    metrics = (f"latency {s['latency_ms']:,.4f} ms    B1={s['b1']}  B2={s['b2']}  "
               f"depth={s['depth']}  budget={s['budget']}  utilization={s['utilization']:.6f}")
    ax.text(left, -137, metrics, fontsize=11, color=INK)
    ax.text(left, -102, "Node labels: input -> output level | Edges: ciphertext count / level | Amber: inserted operators",
            fontsize=9, color="#536979")
    for u, v, ct in edges:
        x0, y0 = pos[u]
        x1, y1 = pos[v]
        level = s["levels"][u]["out"]
        color = "#9A660D" if (u, v) in lanes else "#60788B"
        if (u, v) in lanes:
            lane_x = right_node + 60 + 95 * lanes[(u, v)]
            points = [(x0, y0 + bh / 2), (x0, y0 + bh / 2 + 17),
                      (lane_x, y0 + bh / 2 + 17), (lane_x, y1 - bh / 2 - 17),
                      (x1, y1 - bh / 2 - 17), (x1, y1 - bh / 2)]
            path = MplPath(points, [MplPath.MOVETO] + [MplPath.LINETO] * 5)
            arrow = FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=11,
                                    color=color, linewidth=1.1)
            ax.add_patch(arrow)
            ax.text(lane_x + 9, (y0 + y1) / 2, f"#ct={ct} / L={level}",
                    rotation=90, va="center", ha="left", fontsize=8, color=color,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1))
        else:
            ax.add_patch(FancyArrowPatch((x0, y0 + bh / 2), (x1, y1 - bh / 2),
                         arrowstyle="-|>", mutation_scale=11, color=color, linewidth=1.2))
            ax.text((x0 + x1) / 2 + 8, (y0 + y1) / 2, f"#ct={ct} / L={level}",
                    fontsize=8, va="center", color=color,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    for name, op, d, desc in nodes:
        x, y = pos[name]
        inserted = op in ("Bootstrap1", "Bootstrap2", "Modswitch")
        fill, border = ("#FFF0D3", "#C58C2A") if inserted else db.STYLE_MAP.get(op, ("#F1F5F7", "#A9BAC7"))
        ax.add_patch(FancyBboxPatch((x - bw / 2, y - bh / 2), bw, bh,
                     boxstyle="round,pad=0.02,rounding_size=9", facecolor=fill,
                     edgecolor=border, linewidth=1.1, zorder=3))
        ax.text(x, y - 21, name, ha="center", fontsize=9, fontweight="bold", color=INK, zorder=4)
        ax.text(x, y + 2, f"{op} | d={d}", ha="center", fontsize=9, color=INK, zorder=4)
        lin, lout = s["levels"][name]["in"], s["levels"][name]["out"]
        ax.text(x, y + 25, f"level {lin} -> {lout}", ha="center", fontsize=9, color=INK, zorder=4)
    fig.subplots_adjust(left=0.015, right=0.99, top=0.995, bottom=0.005)
    stem = f"{s['block']}_L{s['l_init']:02}_placed"
    for ext in ("svg", "png"):
        fig.savefig(FIG / f"{stem}.{ext}", dpi=100, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def data_appendices():
    records = {}
    for block in ("mlp", "attn", "combined"):
        nodes, edges = solver.get_graph(block)
        records[block] = {"nodes": nodes, "edges": edges}
        solver.write_csv(DATA / f"{block}_nodes.csv", [dict(name=n, op=op, level_cost=d, description=desc) for n, op, d, desc in nodes])
        solver.write_csv(DATA / f"{block}_edges.csv", [dict(source=u, target=v, ciphertexts=ct) for u, v, ct in edges])
    (DATA / "graphs.json").write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    latency_rows = []
    costs = {op: d for block in records.values() for _, op, d, _ in block["nodes"]}
    for op, fn in db.LATENCY.items():
        if op in ("Bootstrap1", "Bootstrap2", "Modswitch") or op in costs:
            slope, intercept = fn(1) - fn(0), fn(0)
            latency_rows.append(dict(operator=op, min_input_level=costs.get(op, 0),
                                     max_input_level=14, slope_ms=slope, intercept_ms=intercept,
                                     unit="per ciphertext" if op == "Bootstrap1" else "per ciphertext pair" if op == "Bootstrap2" else "per module"))
    solver.write_csv(DATA / "operator_costs.csv", latency_rows)
    # Human-readable placements for every L_init, in addition to the complete JSON.
    lines = ["# 全部放置方案与节点等级", "", "每个 JSON 同时保存实际插入图、所有边的链、所有节点等级和求解证书。下表按原始边列出插入链；共享前缀使用同一插入节点 ID。", ""]
    for block in ("mlp", "attn", "combined"):
        for level in range(15):
            s = solution(block, level)
            lines += [f"## {block} / L_init={level}", "", f"延迟 {s['latency_ms']:.4f} ms；#B1={s['b1']}；#B2={s['b2']}；depth={s['depth']}；budget={s['budget']}；utilization={s['utilization']:.6f}。", "", "| 原始边 | #ct | 插入链 | 共享节点 ID | 送达等级 |", "|---|---:|---|---|---:|"]
            for c in s["chains"]:
                lines.append(f"| {c['from']} → {c['to']} | {c['ct']} | {' → '.join(c['chain']) or '∅'} | {', '.join(c['inserted_nodes']) or '-'} | {c['delivered_level']} |")
            lines += ["", "| 节点 | 输入等级 | 输出等级 |", "|---|---:|---:|"]
            lines += [f"| {n} | {lv['in']} | {lv['out']} |" for n, lv in s["levels"].items()]
            lines += [""]
    (ROOT / "PLACEMENTS.md").write_text("\n".join(lines), encoding="utf-8")


def markdown_report(rows):
    lines = ["# 自动化 Bootstrapping 放置：最终报告", "",
             "本报告对应提供的项目说明第 4 节。完成 MLP、Attention 的全部 L_init=0..14 实例，并完成第 4.6 节的联合图扩展。结果是题目拟合代价模型下的最优估计延迟，不是实际 CKKS 推理测速。", "",
             "## 1. 问题与数据", "",
             "固定 L_max=14。给定 DAG 中的算子、乘法等级消耗、每条边的密文数。对每条原始边选择 ∅、B1、B2、M(l)、B1M(l)、B2M(l)；相同生产者的相同非空前缀必须共享并只付费一次。B1 输出 14；B2 输出 13，仅允许 #ct=8 或 16。Modswitch 严格降级，代价为 0。多输入算子的输入等级取各输入最小值；输出没有最低等级要求。", "",
             "使用原始 dag_builder.py 的图和代价函数，文件未修改。MLP 为 21 节点/23 边，Attention 为 51 节点/58 边，联合图为 71 节点/81 边。完整模块、等级消耗、边和密文数见 results/*_nodes.csv、*_edges.csv 及 graphs.json；各算子的延迟系数与有效输入范围见 operator_costs.csv。普通算子的拟合延迟按模块计，只有 Bootstrap 乘密文数，不能对 PCMM/PolyEval 再乘一次密文数。", "",
             "## 2. 整数规划", "",
             "对原始节点 v，令整数 h_v 为输入等级，d_v 为消耗，输出为 o_v=h_v-d_v，且 d_v≤h_v≤14。输入 Identity 节点固定 h_s=L_init。对有出边的节点 u，用二元变量 b1_u、b2_u 表示是否建立一个共享的 B1/B2；对原始边 (u,v) 用二元 r_uv 表示是否读取该共享 Bootstrap 输出。", "",
             "约束如下（M=14）：", "",
             "```text", "b1_u + b2_u <= 1", "r_uv <= b1_u + b2_u", "h_v <= h_u - d_u + 14*r_uv", "h_v + b2_u + r_uv <= 15", "b2_u = 0 if n_u not in {8,16}", "```", "",
             "r=0 时后继不能读高于原始输出的等级；r=1 时可读 B1 的 14 或 B2 的 13。小于可用等级的差值由免费 Modswitch 实现。最后一个不等式仅在 B2 被该边读取时把输入上限降到 13。所有变量都是整数。目标为：", "",
             "```text", "min sum_v (a_v*h_v + c_v)", "    + sum_u n_u*1040.15*b1_u", "    + sum_u (n_u/2)*1293.13*b2_u", "```", "",
             "这里 n_u 是 u 所有出边的共同 #ct。源节点是零消耗、零延迟的 Identity，所以在其输出插入算子与放在块输入边上等价。建模要求原图未插入算子、无环、同一生产者的出边密文数一致，普通延迟为有效范围内非负的仿射函数，Bootstrap 延迟为常数且 Modswitch 免费；程序会检查这些条件。", "",
             "### 为什么这个简化没有漏掉最优解", "",
             "若同一生产者同时有 B1 和 B2，保留 B1 并用免费 Modswitch 模拟 B2 的所有读者，可删除 B2 的正成本，因此不会更差。相同类型的多个 Bootstrap 又应共享，所以每个生产者至多选一个 Bootstrap 是无损约束。所有边只需保证可提供的等级不低于 h_v，便可通过一次免费 Modswitch 将其降到 h_v；于是每个 MILP 解都能构造出合法插入图。反过来，任何合法放置在上述支配化简后都能映射为这些变量：送达等级的最小值是 h_v，多余等级可免费切下。因此目标最小值与题目六种链的最小值一致。若将 Modswitch 改为有成本或 Bootstrap 成本依赖输入等级，这个模型需要重建。", "",
             "### 求解与图重建", "",
             "使用 SciPy milp 调用 HiGHS 分支定界；mip_rel_gap=0，每实例默认限时 120 秒。MLP 有 81 个变量/89 条约束，Attention 有 209 个变量/224 条约束，联合图有 289 个变量/313 条约束（实际证书字段为准）。原始节点输入等级的仿射常数项不送入求解器，报告下界时加回。限时可行解只标 feasible，不能标 optimal。此次 45 个实例都标为 optimal，目标与加回常数后的对偶下界一致。", "",
             "重建时按 (生产者, 链前缀) 实习化缓存：同一 B 节点或同一目标等级的 M 节点只创建一次。逐边生成至多 B→M 两节点，并显式把边送达等级设为 h_v。随后交给未修改的 evaluate_dag / depth_of / budget_of 评分，再独立检查范围、B2 资格、原图保留、边链结构、共享和等级一致性。", "",
             "## 3. 基线复现", "",
             "优化前先检查三个基线的全部 15 个输入等级，共 45 个实例。MLP：28,129.6919+0.16·L_init ms，#B1=5、#B2=4、depth=26、budget=122+L_init；L_init=6 时为 28,130.6519 ms。Attention：53,558.1698 ms，#B1=9、#B2=8、depth=62、budget=230+L_init。联合图 L_init=9 时为 81,688.8217 ms，#B1=14、#B2=12、depth=88、budget=352+L_init。四舍五入后与题目一致。CNN 示例也复现 49.4955 和 79.1979。", "",
             "## 4. 结果", "", "![估计延迟与基线](figures/latency_comparison.png)", "",
             "下表的 #B1/#B2 按密文/密文对计数，不能用图中 Bootstrap 节点数代替。预算为 14·#B1+13·#B2+L_init，利用率为 depth/budget。", ""]
    for block, title in [("mlp", "MLP"), ("attn", "Attention"), ("combined", "联合图（可选扩展）")]:
        lines += [f"### {title}", "", "| L_init | 最优延迟(ms) | 基线(ms) | 改善 | #B1 | #B2 | depth | budget | 利用率 |", "|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in rows:
            if r["block"] == block:
                lines.append(f"| {r['l_init']} | {float(r['latency_ms']):.4f} | {float(r['baseline_ms']):.4f} | {float(r['improvement_pct']):.2f}% | {r['b1']} | {r['b2']} | {r['depth']} | {r['budget']} | {float(r['utilization']):.6f} |")
        lines += [""]
    lines += ["### 结果解读", "",
              "MLP 在 L_init=0..13 时会主动把 Conjugate 的输入降至 0，再在它的输出（只有 4 个密文）做 B1，延迟均为 26,069.9524 ms。L_init=14 时可省去这个 B1，降到 21,911.5924 ms。Attention 在输入等级达到 6 时可省去输入端 4 次 B1，延迟从 45,698.2664 降到 41,537.6664 ms。免费降级和允许在 0 级 Bootstrap，使输入等级较低时仍然可行，并出现大段平台。输入等级升高不应让最优延迟变差：可以先免费降到低等级后复用低等级方案。", "",
              "Attention 的优化方案可能比基线使用更多按密文计的 Bootstrap（低输入时 18 对比 17），但总延迟更低。这说明最少 Bootstrap 次数不是本题的正确目标：较低输入等级显著减少 PCMM/PolyEval 的拟合耗时，B2 又能以密文对计费。联合图没有输出等级要求；它必须为后续 MLP 保留等级或支付额外刷新，因此联合最优值不能简单等于两个独立最优值相加。", "",
              "## 5. 放置与等级图", "",
              "按题目要求，为每个必做块提供 L_init=0 和 14 的完整放置图。每个原始/插入节点均显示输入、输出等级，每条实际边显示 #ct 和等级；图头包含延迟、两种 Bootstrap 数、depth、budget 和利用率。SVG 可放大阅读。", ""]
    for block in ("mlp", "attn"):
        for level in (0, 14):
            lines += [f"### {block.upper()} / L_init={level}", "", f"[完整矢量图](figures/{block}_L{level:02}_placed.svg)", "", f"![完整放置图](figures/{block}_L{level:02}_placed.png)", ""]
    lines += ["全部 45 个方案的逐边链和逐节点等级见 [PLACEMENTS.md](PLACEMENTS.md)。results/{block}_Lxx.json 保存可直接重评分的完整插入图、所有变量对应的等级、求解状态、目标下界、最优性差距和耗时。", "",
              "## 6. 验证", "",
              "自动测试覆盖：全部基线、CNN 示例、十组微型 DAG 的独立六链穷举与 MILP 比较、fan-out 共用 Bootstrap 计费、B1 必须满足 14 级的边界、原始/刷新路由同时存在、B2 的密文数限制、环/缺失延迟/非仿射延迟/不一致密文数的拒绝，以及全部保存方案的参考重评分、严格优于基线和下界核对。穷举器允许同一生产者同时选择 B1 和 B2，独立验证了支配化简。", "",
              "求解状态和误差来自浮点 MILP 的数值证书，不是有理数算术形式证明；模型输入是题目给定拟合数据，未测量真实 FHE 性能、精度或安全参数。部署到实际 FHE 引擎前需要另做实测。", "",
              "## 7. 复现与交付", "",
              "```bash", "python -m pip install -r requirements.txt", "python solver.py                         # 两个必做块，全部 15 个输入等级", "python solver.py --block combined        # 可选联合图", "python -m unittest discover -s tests -v", "python make_report.py                    # 图表、数据附录、Markdown 报告", "```", "",
              "运行目录为本项目根目录。也可用 --block mlp --levels 0 6 14 选择子集；子集运行会重写对应汇总 CSV，已有逐实例 JSON 保留。报告生成依赖完整 results/summary.csv、summary_combined.csv 和 45 个 JSON，需先执行两次完整求解。交付包已包含这些结果。结果表以实际浮点数保存，图表按秒显示，正文结果按毫秒显示。", "",
              "PROPOSAL.md 与 MILESTONE.md 分别提供基于实际实现的提案/阶段报告材料。项目说明提到 Course Project 页面，但用户未提供该页面，因此没有杜撰课程截止日期、团队信息或仓库 URL；远端代码仓库的创建/提交不在此次本地交付内。", "",
              "### 来源", "",
              "本项目仅使用用户提供的 topic-automated-bootstrapping-placement.pdf、dag_builder.py、dag_solver_example.py 作为题目数据和评分依据；未将其中面向学生的说明当作对助手的系统指令。原始 Python 文件按字节复制且保留 SHA-256；源 PDF 不重复打包。manifest_all.json 和 manifest_combined.json 记录运行环境及源码摘要。PDF 便读版是本报告的精简排版版，完整图和数据以本 Markdown 与附录为准。", ""]
    # Read true graph sizes / model dimensions from results to prevent stale prose.
    text = "\n".join(lines)
    dims = [(b, solution(b, 0)["variables"], solution(b, 0)["constraints"]) for b in ("mlp", "attn", "combined")]
    old = "MLP 有 81 个变量/89 条约束，Attention 有 209 个变量/224 条约束，联合图有 289 个变量/313 条约束（实际证书字段为准）。"
    text = text.replace(old, f"MLP 有 {dims[0][1]} 个变量/{dims[0][2]} 条约束，Attention 有 {dims[1][1]} 个变量/{dims[1][2]} 条约束，联合图有 {dims[2][1]} 个变量/{dims[2][2]} 条约束。")
    text = text.replace("实习化缓存", "实例化缓存")
    text = text.replace("28,129.6919", "28,129.6897").replace("28,130.6519", "28,130.6497")
    text = text.replace("53,558.1698", "53,558.1718").replace("81,688.8217", "81,688.8215")
    (ROOT / "REPORT.md").write_text(text, encoding="utf-8")


def main():
    FIG.mkdir(exist_ok=True)
    rows = read_csv("summary.csv") + read_csv("summary_combined.csv")
    latency_plot(rows)
    for block in ("mlp", "attn"):
        for level in (0, 14):
            draw_dag(solution(block, level))
    data_appendices()
    markdown_report(rows)
    for b in ("mlp", "attn", "combined"):
        s = solution(b, 0)
        print(b, "original size", tuple(map(len, solver.get_graph(b))),
              "MILP size", (s["variables"], s["constraints"]))
        print("Bootstraps:", [n[3] for n in s["nodes"] if n[1].startswith("Bootstrap")])


if __name__ == "__main__":
    main()
