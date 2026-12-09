"""Regenerate figures, full placed DAGs and data appendices from saved results."""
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
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.7))
    for ax, block, title in zip(axes, ["mlp", "attn", "combined"], ["MLP", "Attention", "Connected (optional)"]):
        data = [r for r in rows if r["block"] == block]
        x = [int(r["l_init"]) for r in data]
        ax.plot(x, [float(r["baseline_ms"]) / 1000 for r in data], "--", c=ORANGE, lw=2, label="Baseline")
        y = [float(r["latency_ms"]) / 1000 for r in data]
        ax.step(x, y, where="post", c=BLUE, lw=2, label="MILP optimum")
        ax.plot(x, y, "o", c=BLUE, ms=4)
        threshold = 14 if block == "mlp" else 6
        drop = y[threshold - 1] - y[threshold]
        ax.axvline(threshold, color=BLUE, ls=":", alpha=.35)
        ax.text(.04, .15, f"At input {threshold}: 4 fewer B1 refreshes\n"
                f"Latency drop = {drop:.5f} s", transform=ax.transAxes,
                fontsize=9, color=INK,
                bbox=dict(boxstyle="round,pad=.35", fc="white", ec="#d8e1e7", alpha=.95))
        ax.set(title=title, xlabel="Input level $L_{init}$ (integer)", ylabel="Model-estimated latency (s)", xticks=[0, 3, 6, 9, 12, 14])
        ax.grid(axis="y", alpha=0.18)
        ax.legend(frameon=False, fontsize=9, loc="upper right")
    fig.suptitle("Shared bootstrapping placement | all solver gaps = 0", fontsize=17, x=0.035, ha="left")
    fig.text(.5, .015, "Markers are the 15 evaluated integer inputs; step lines guide the eye. Modswitch has zero cost in the supplied model.",
             ha="center", fontsize=9, color="#536979")
    fig.tight_layout(rect=[0, .045, 1, 0.90])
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


def main():
    FIG.mkdir(exist_ok=True)
    rows = read_csv("summary.csv") + read_csv("summary_combined.csv")
    latency_plot(rows)
    for block in ("mlp", "attn"):
        for level in (0, 14):
            draw_dag(solution(block, level))
    data_appendices()
    print("Updated figures/ and PLACEMENTS.md from the saved 45 placements.")


if __name__ == "__main__":
    main()
