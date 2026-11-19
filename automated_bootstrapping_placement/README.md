# Automated Bootstrapping Placement

本项目完成给定 Transformer MLP 和 Attention 的自动 Bootstrap / Modswitch 放置，并包含可选的联合图优化。两个原始 Python 文件保持不变，新增 MILP 求解器、独立验证和报告生成代码。

## 开始运行

Python 3.11 或更高版本，在当前目录执行：

```bash
python -m pip install -r requirements.txt
python solver.py
python solver.py --block combined
python -m unittest discover -s tests -v
python make_report.py
```

默认分别求解 0..14 的输入等级，结果写到 `results/`。单个实例示例：

```bash
python solver.py --block mlp --levels 14 --output scratch_results
python solver.py --block attn --levels 0 6 14 --time-limit 60 --output scratch_results
```

每实例默认限时 120 秒。只有求解器证明最优时状态才为 `optimal`；限时返回方案标为 `feasible`。不能把后者当作最优解。

## 已完成结果

| 图 | 输入等级 | 最优估计延迟(ms) | 相对基线降低 |
|---|---|---:|---:|
| MLP | 0..13 | 26,069.9524 | 7.32%..7.33% |
| MLP | 14 | 21,911.5924 | 22.11% |
| Attention | 0..5 | 45,698.2664 | 14.68% |
| Attention | 6..14 | 41,537.6664 | 22.44% |
| 联合图（可选） | 0..5 | 71,768.2188 | 12.14% |
| 联合图（可选） | 6..14 | 67,607.6188 | 17.24% |

全部 45 个实例的求解器 gap=0，且均严格优于对应输入等级下的基线。延迟为题目模型的估计值；没有运行真实同态加密引擎。

## 交付内容

- `solver.py`：输入验证、MILP、共享前缀图重建、参考评分、CLI。
- `tests/test_solver.py`：基线、CNN、小图六链穷举、共享、边界和保存结果验证。
- `REPORT.md`：完整中文报告（建模、无损化简证明、45 行结果、图和局限）。
- `REPORT.pdf`：便读版报告及完整放置图附录。
- `PROPOSAL.md` / `MILESTONE.md`：提案和阶段总结材料。
- `PLACEMENTS.md`：全部 45 个放置方案的逐边链与逐节点等级。
- `results/summary.csv` / `summary_combined.csv`：必做/联合结果。
- `results/baselines.csv`：全部基线复现。
- `results/*_Lxx.json`：每实例的实际插入 DAG、逐边链、节点等级及最优性证书。
- `results/*_nodes.csv` / `*_edges.csv` / `operator_costs.csv`：题目图和代价表。
- `results/manifest_*.json` / `validation.txt`：环境、源码哈希和测试记录。
- `figures/`：延迟曲线和两块各两个输入等级的完整 SVG/PNG 放置图。

`make_report.py` 会读取全部结果并重新生成图、Markdown 报告和数据附录。PDF 为可选文档步骤：`python -m pip install reportlab`，然后 `python build_pdf_report.py`。Windows 自动使用系统宋体；其他平台使用 ReportLab 的标准中文 CID 字体。

## 模型适用范围

L_max 固定为 14；B2 仅可作用于 8 或 16 个密文。免费 Modswitch、常数 Bootstrap 代价和普通算子的仿射代价是建模前提。共享 Bootstrap 在生产者级别计费，边级变量只决定读取原始输出还是共享刷新输出。允许同一生产者的不同后继分别读这两条路径。

原始输入节点为零代价 Identity，可以在其输出放置输入边上的算子。输出等级没有额外约束。使用原始评分器对每个重建图再次计分。若更改代价模型或 B2 资格，需要同步修改建模和验证。

源文件哈希保存在 manifest 中。未创建远端 Git 仓库；未假定课程网页中未提供的截止日期或报告模板。全部新增文件均在当前交付目录，未改动用户原始目录。
