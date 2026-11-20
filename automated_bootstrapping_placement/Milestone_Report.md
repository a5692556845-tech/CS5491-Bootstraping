Automated Bootstrapping Placement for Encrypted Inference

CS5491 - Project Milestone Report

Jinhong HUANG (72655957); Haoran CHEN (72655797); Qi ZHANG (72655379)

Report revision: 20 November 2026

## 1. Problem, motivation and scope

Following our October 10 proposal, we study automatic Bootstrap1, Bootstrap2 and Modswitch placement in encrypted Transformer DAGs. Multiplication consumes ciphertext levels, while refreshing them is costly. Fan-out and residual paths require shared refresh accounting and compatible input levels. The milestone includes an exact solver, reconstructed DAGs and preliminary evaluation for every required input.

The objective is total modeled latency, including ordinary operators and inserted refreshes. Minimizing only the number of Bootstraps can miss cheaper working levels. Each original edge may use one of six chains: empty, B1, B2, M(l), B1M(l), B2M(l). A common producer and common nonempty prefix identify one shared inserted node.

## 2. Exact method

Let h(v) be the integer input level, d(v) the original level cost, and n(u) the ciphertext count on the outgoing edges of producer u. Require d(v) ≤ h(v) ≤ 14 and fix input Identity nodes to L_init. B1 restores 14 at 1040.15 ms per ciphertext; B2 restores 13 at 1293.13 ms per pair, only for 8 or 16 ciphertexts. Modswitch is free; output levels have no additional requirement.

Binary b1(u), b2(u) select a shared refresh; binary r(u,v) selects refreshed rather than raw delivery. Disable b2(u) when ineligible. The constraints are:

`b1(u) + b2(u) ≤ 1;    r(u,v) ≤ b1(u) + b2(u)`

`h(v) ≤ h(u) - d(u) + 14r(u,v)`

`h(v) + b2(u) + r(u,v) ≤ 15`

For ordinary cost a(v)h(v)+c(v), define C = Σ_v [a(v)h(v)+c(v)]. Minimize:

`C + Σ_u n(u)[1040.15b1(u) + 646.565b2(u)]`

The reduction to one refresh type is exact: if both types are selected at a producer, B1 can serve every B2 reader after free downward switching. Removing B2 saves positive cost. Every feasible level/route assignment expands to a permitted chain by switching down to h(v); incoming levels can thus be aligned. Raw and refreshed readers may coexist.


---

## 3. Experimental setup and preliminary results

No external dataset is required. We use the supplied empty MLP (21 nodes, 23 edges) and Attention (51, 58), plus the optional connected graph (71, 81). At L_max=14, all 15 integer inputs 0-14 give 30 required and 15 optional instances. Each is compared with its own official baseline.

SciPy milp/HiGHS uses a 120-second limit per case and mip_rel_gap=0. Model sizes are 84/89, 209/224 and 292/313 variables/constraints, respectively. All 45 saved cases reach optimal status with reported gap zero and strictly beat their baseline. Latencies below are in ms; L denotes L_init.

| Block | L_init | Latency (ms) | B1/B2 | D | Budget | Utilization |
|---|---|---|---|---|---|---|
| MLP | 0-13 | 26069.9524 | 4/4 | 26 | 108+L | 26/(108+L) |
| MLP | 14 | 21911.5924 | 0/4 | 26 | 66 | 0.393939 |
| Attention | 0-5 | 45698.2664 | 10/8 | 62 | 244+L | 62/(244+L) |
| Attention | 6-14 | 41537.6664 | 6/8 | 62 | 188+L | 62/(188+L) |
| Connected | 0-5 | 71768.2188 | 14/12 | 88 | 352+L | 88/(352+L) |
| Connected | 6-14 | 67607.6188 | 10/12 | 88 | 296+L | 88/(296+L) |

B1 counts ciphertext refreshes; B2 counts pair refreshes, not inserted nodes. Total count is B1+B2. D is level-cost depth; budget=14B1+13B2+L and utilization=D/budget. The table covers every input through constant-latency ranges; full per-input values and placements are included in results/ and PLACEMENTS.md.

Figure 1. Estimated latency at every integer input. Solid lines: optimized; dashed lines: official baselines.

![Estimated latency](figures/report_latency.png)

Baseline latency is 28129.6897+0.16L ms for MLP, 53558.1718 ms for Attention, and 81688.8215 ms for the connected graph. Latency reductions are 7.32-22.11%, 14.68-22.44%, and 12.14-17.24%, respectively. The supplied baseline counts and rounded example scores are reproduced.


---

## 4. Why each graph has only one latency drop

The plateaus follow the supplied model: Modswitch is free, refresh cost is constant, and a refresh resets the available level. A higher input can reuse a lower-level solution. This guarantees nonincreasing optimal latency at these zero-cost input boundaries, without requiring a reduction at every level.

## MLP: the threshold is input 14

For inputs 0-13, the saved optimum runs Conj_X_mlp at level 0 and then shares one B1 node across its four output ciphertexts. The following prefix consumes 1+2+1+8+2=14 levels in Mul_mask, PCMM3, Mul_affine, GELU and PCMM4. At input 14 it uses the original input and removes this B1 node; the later B2 remains.

Saving four B1 ciphertext refreshes removes 4×1040.15=4160.60 ms. Conjugate now runs at 14 instead of 0, adding 14×0.16=2.24 ms. The net drop is 4158.36 ms, exactly 26069.9524-21911.5924.

## Attention and connected graph: the threshold is 6

The optimal Q/K prefix consumes 2 levels in PCMM1 and 4 in QK multiplication. At input 6 it can use raw input and remove the four-ciphertext B1 after X_in_attn. Other working levels and refresh costs stay fixed, so the saving is 4160.60 ms. At larger inputs, free switching preserves these levels.

In the connected optimum, X_out_attn is at level 0. This internal output supplies MLP; its level differs from external L_init. External input 14 therefore does not also remove the MLP front refresh. This explains the saved optimum; the optimizer still considers other feasible placements.

| Case / L | Ordinary | B1 cost | B2 cost | Total |
|---|---|---|---|---|
| MLP / 13 | 16736.8324 | 4160.6000 | 5172.5200 | 26069.9524 |
| MLP / 14 | 16739.0724 | 0.0000 | 5172.5200 | 21911.5924 |
| Attn / 5 | 24951.7264 | 10401.5000 | 10345.0400 | 45698.2664 |
| Attn / 6 | 24951.7264 | 6240.9000 | 10345.0400 | 41537.6664 |
| Conn / 5 | 41688.5588 | 14562.1000 | 15517.5600 | 71768.2188 |
| Conn / 6 | 41688.5588 | 10401.5000 | 15517.5600 | 67607.6188 |

All components are ms; every real shared node is charged once. Modswitch contributes zero. Full node costs and threshold differences are saved under results/audit/.

A further insight is that low-input optimized Attention uses 18 refresh units versus 17 in its baseline, yet is faster. Ordinary operators run at cheaper input levels, showing why refresh count alone is an unsuitable objective.


---

## 5. Validation and progress

The saved validation log contains 13 passing test methods. The supplied CNN exhaustive reference reproduces 49.4955 ms with one refresh at L_init=L_max=14, and 79.1979 ms with three at 10. An independent enumerator checks all six chain types on ten tiny DAGs, permits both refresh types at a producer, and matches the compact MILP.

Each reconstructed DAG preserves original nodes and edges, shares common prefixes, enforces B2 eligibility and level bounds, and aligns incoming levels. Unmodified evaluate_dag, depth_of and budget_of score the actual inserted graph. Scores agree with objectives and lower bounds within 1e-5 ms. Tests also cover shared/raw fan-out, boundary levels and invalid graph/cost rejection.

A separate audit re-solves all 45 cases using one-hot levels, tabulated node costs and edge delivery choices. It permits simultaneous B1 and B2 and avoids the compact model's affine fitting, big-M constraints and dominance reduction. All objectives match, with zero reported gaps. Both formulations use HiGHS; this cross-checks modeling, rather than different optimization engines.

The required proposal experiments and optional connected graph are complete at this milestone. MILP solved the instances directly, so the planned DP/beam fallback was not needed. A greedy comparator remains an optional extension. Next steps are TA feedback, final report review and freezing a reproducible public repository commit.

## 6. Reproducibility and limitations

Recorded experiments use Python 3.14.7, NumPy 2.5.3, SciPy 1.18.1 and Matplotlib 3.11.2. Sources, complete JSON placements, CSV metrics, source hashes and audit evidence are included. From the repository root:

```bash
python -m pip install -r requirements.txt
python solver.py
python solver.py --block combined
python -m unittest discover -s tests -v
python audit_results.py --independent
```

All latency values are fitted-model estimates, not measured CKKS execution. Accuracy and hardware speedup were not evaluated. Optimality is a floating-point certificate under free Modswitch, fixed refresh costs and the supplied operator costs; different assumptions require a revised model.

Source materials: our October 10 proposal, the supplied Automated Bootstrapping Placement handout, and the unmodified dag_builder.py / dag_solver_example.py.
