# Automated Bootstrapping Placement for Encrypted Inference

CS5491 project milestone, 22 November 2026.

**Jinhong HUANG (72655957); Haoran CHEN (72655797); Qi ZHANG (72655379)**

An exact MILP places shared Bootstrap1, Bootstrap2 and free Modswitch operators in the supplied Transformer DAGs. It minimizes the assignment's estimated total latency, reconstructs an actual inserted DAG, and checks it using the unmodified reference scorer. The implementation follows our [project proposal](docs/Project_Proposal.pdf).

Read the [milestone report (PDF)](REPORT.pdf), [editable report](REPORT.md), [proposal alignment](docs/PROPOSAL_ALIGNMENT_ZH.md), or [中文：为什么延迟只有一次骤减](docs/LATENCY_ANALYSIS_ZH.md).

![Estimated latency over all integer inputs](figures/latency_comparison.png)

## Results

| Block | Input levels | Optimal estimated latency (ms) | Reduction from baseline |
|---|---|---:|---:|
| MLP | 0–13 | 26,069.9524 | 7.32–7.33% |
| MLP | 14 | 21,911.5924 | 22.11% |
| Attention | 0–5 | 45,698.2664 | 14.68% |
| Attention | 6–14 | 41,537.6664 | 22.44% |
| Connected (optional) | 0–5 | 71,768.2188 | 12.14% |
| Connected (optional) | 6–14 | 67,607.6188 | 17.24% |

All 45 compact-model solves report optimal status and gap zero, and beat the corresponding reference placement. A second, tabulated-level MILP independently checks these objective values. Both models use SciPy/HiGHS. These are model estimates; real encrypted inference and hardware latency were not measured.

The plateaus are expected under free Modswitch and constant refresh costs. At input 14, MLP saves four B1 ciphertext refreshes but spends 2.24 ms more on Conjugate: its net drop is **4158.36 ms**. At input 6, Attention and the connected graph each save four B1 refreshes: **4160.60 ms**. B1/B2 counts denote ciphertext/pair refreshes, rather than inserted DAG node counts. Full accounting is in [the audit](results/audit/).

## Run

Use Python 3.11 or later, from the repository root:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Saved results are included; no external dataset or solver license is required. To recompute the compact model:

```bash
python solver.py
python solver.py --block combined
```

The first command solves the 30 required MLP/Attention instances; the second solves the optional 15 connected instances. A single instance without overwriting the included results:

```bash
python solver.py --block mlp --levels 14 --output scratch_results
python solver.py --block attn --levels 0 6 14 --time-limit 120 --output scratch_results
```

Each instance has a 120-second default limit. A feasible incumbent after a limit is labeled `feasible`, not `optimal`. The delivered results were obtained with Python 3.14.7, NumPy 2.5.3, SciPy 1.18.1 and Matplotlib 3.11.2; exact library versions are in `requirements-tested.txt` and experiment manifests. `requirements.txt` supports compatible versions on other Python platforms. Runtime and tied placements may differ; compare feasibility, objective and bounds.

## Audit and regenerate artifacts

```bash
python audit_results.py
python audit_results.py --independent
python make_report.py
python -m pip install -r requirements-report.txt
python build_report.py
```

The basic audit rechecks all saved DAGs and creates per-node/per-component costs. `--independent` also solves all 45 cases with a larger discrete-level model; it can take several minutes. `make_report.py` regenerates plots, full placed DAG figures and `PLACEMENTS.md`. `build_report.py` regenerates the proposal-aligned PDF and Markdown from the included results and audit records; it does not solve optimization problems. It uses system Times fonts on Windows, with ReportLab's bundled Vera fonts as a portable fallback.

## Repository contents

| File or directory | Purpose |
|---|---|
| `dag_builder.py`, `dag_solver_example.py` | Unchanged course-provided graphs, scorer and CNN exhaustive reference |
| `solver.py` | Compact exact MILP, shared-prefix reconstruction, independent structural validation, CLI |
| `audit_results.py` | Cost decomposition and separate discrete-level MILP formulation |
| `tests/` | CNN/baseline regressions, exhaustive tiny DAGs, shared routes and saved-result checks |
| `results/summary.csv`, `summary_combined.csv` | Every proposed metric for 30 required and 15 optional instances |
| `results/*_Lxx.json` | Actual inserted DAG, edge chains, node levels, objective, bound and solver gap |
| `results/audit/` | All-input formulation cross-check, node costs, discontinuities and hashes |
| `results/baselines.csv`, `manifest_*.json`, `validation.txt` | Reference comparisons, original source hashes and test record |
| `figures/` | Annotated integer-input plot and complete MLP/Attention placements (PNG/SVG) |
| `PLACEMENTS.md` | Human-readable chains and node levels for all 45 instances |
| `REPORT.pdf`, `REPORT.md`, `docs/` | Current report, original team proposal, scope alignment and latency explanation |

## Scope

The required proposal experiments are complete: MLP and Attention, input levels 0–14, maximum level 14, official baselines, CNN validation, latency/Bootstrap count/depth/budget/utilization. The optional connected graph is included. A greedy comparator remains optional and was not implemented. MILP and CP-SAT were alternative exact methods; DP/beam search were fallback plans, unnecessary for these instances.

The model assumes free downward switching, positive constant Bootstrap costs, affine ordinary operator costs, consistent fan-out ciphertext counts, and zero-cost Identity source boundaries. B2 is allowed only for 8 or 16 ciphertexts and restores level 13; B1 restores 14. Original outputs have no extra required final level. Sharing is charged once per producer/prefix, while raw and refreshed routes may coexist. Model changes require corresponding solver and validation changes.

## Milestone submission

The supplied assignment screenshot gives **22 November 2026, 11:59 pm** as the milestone deadline and describes a report draft plus supporting code as example materials. It grades pass/fail. The screenshot does not show the course timezone or the linked Course Project page's code submission rules. The later availability closing date is not the deadline. This repository provides the report and reproducible code for that milestone; consult the course page for the final upload location and format.
