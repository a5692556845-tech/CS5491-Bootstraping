# Automated Bootstrapping Placement for Encrypted Inference

Automated Bootstrapping Placement

for Encrypted Inference

Project Milestone Report

Jinhong HUANG (72655957); Haoran CHEN (72655797); Qi ZHANG (72655379)

Progress as of 19 November 2026

## 1 Problem and motivation

This project follows the proposal dated October 10, 2026 [1]. We study automatic placement of Bootstrap1, Bootstrap2 and Modswitch in encrypted Transformer computation graphs. Multiplication consumes ciphertext levels, while refreshing them incurs substantial latency. Skip connections and fan-out require a model that accounts for input alignment and shares inserted operators across successors.

The objective is total estimated inference latency under the provided model. It includes the level dependent costs of ordinary operators as well as refresh costs. A refresh that serves several successors is paid once, so an independent per-edge decision or a minimum Bootstrap count alone does not describe the intended optimization problem.

## 2 Progress against the proposal

| Proposal commitment | Implementation and evidence |
|---|---|
| MLP and Attention DAGs | The supplied graphs, level costs and latency functions are used unchanged. |
| Exact MILP or CP-SAT | Implemented MILP with integer levels and binary shared refresh and route variables. |
| CNN and baseline validation | CNN exhaustive reference reproduced; all 45 baseline evaluations match. |
| Inserted DAG and official scoring | Real shared Bootstrap and Modswitch nodes are reconstructed and rescored. |
| All input levels and metrics | Both required blocks solved at inputs 0 to 14; all five proposed metrics recorded. |
| Optional extensions | Connected graph completed; optional greedy comparison has not been implemented. |

The proposal presented MILP and CP-SAT as alternatives, and dynamic programming or beam search as fallbacks if the exact model became too large. The compact MILP solved all instances to a reported gap of zero, so those fallbacks were not needed.


---

## 3 Problem formulation and exact method

Let G=(V,E) be the original DAG, d_v the level cost of node v, and n_u the common ciphertext count on the outgoing edges of producer u. The decision for each edge is one of the proposal's six chains: empty, B1, B2, M(l), B1M(l), or B2M(l). Chains with a common producer and common nonempty prefix share a real inserted node.

L_max is fixed at 14. For an ordinary operator, input h_v produces raw output h_v-d_v, which must be nonnegative. Input Identity nodes read L_init. Multi-input nodes use compatible inputs at their minimum level. Bootstrap1 restores level 14 at 1040.15 ms per ciphertext. Bootstrap2 restores level 13 at 1293.13 ms per pair and is allowed only for 8 or 16 ciphertexts. Modswitch is free and strictly lowers its input; the block output has no additional level requirement.

For every original node, h_v is integer with d_v <= h_v <= 14; input nodes are fixed to L_init. Binary b1_u and b2_u select a refresh shared at producer u. Binary r_uv selects whether edge (u,v) reads that refresh or the raw output. The core constraints are:

`b1_u + b2_u <= 1`

`r_uv <= b1_u + b2_u`

`h_v <= h_u - d_u + 14*r_uv`

`h_v + b2_u + r_uv <= 15`

Bootstrap2 is disabled when n_u is not 8 or 16. A raw route cannot supply more than the raw output; a refreshed route is capped at 14 or 13. A free Modswitch can remove any excess over the successor's chosen h_v. If ordinary node latency is a_v h_v+c_v, the objective is:

`min sum_v(a_v*h_v+c_v) + sum_u n_u*(1040.15*b1_u+646.565*b2_u)`

## Why the compact formulation is sufficient

If a producer uses both Bootstrap types, its Bootstrap1 can serve every Bootstrap2 reader after free downward switching. Removing Bootstrap2 saves positive cost, so at most one refresh type is needed at a producer in an optimum. Duplicate refreshes of the same type must already be shared. Conversely, a feasible level and route assignment can be expanded into one of the six chains on each edge by explicitly switching down to the successor's h_v. These transformations retain an optimum of the proposal's decision space.

SciPy milp calls HiGHS with mip_rel_gap=0 and a configurable time limit. Model sizes are 84 variables/89 constraints for MLP, 209/224 for Attention, and 292/313 for the connected graph. Only a completed solver proof is labeled optimal. Reconstruction interns each (producer, prefix), creates the actual DAG, and checks its score with evaluate_dag, depth_of and budget_of from the unmodified handout [2].


---

## 4 Evaluation methodology and results

As proposed, there is no external dataset. Benchmarks are the provided empty graphs and their baseline placements. MLP has 21 nodes/23 edges and depth 26; Attention has 51/58 and depth 62. The optional connected graph has 71/81 and depth 88. Both required blocks are evaluated for all 15 input levels, yielding 30 required instances; the extension contributes another 15.

Reported metrics are estimated latency, Bootstrap count, level cost depth, budget and utilization. Let B1 count ciphertext refreshes and B2 count pair refreshes. Total Bootstrap count is B1+B2; budget is 14*B1+13*B2+L_init; utilization is depth/budget. All 45 saved instances are feasible, strictly improve on their own baseline, and have reported gap zero. The table groups inputs with identical optimal latency.

| Block | L_init | Latency ms | Reduction | B1 | B2 |
|---|---|---|---|---|---|
| MLP | 0 to 13 | 26069.9524 | 7.32 to 7.33% | 4 | 4 |
| MLP | 14 | 21911.5924 | 22.11% | 0 | 4 |
| Attention | 0 to 5 | 45698.2664 | 14.68% | 10 | 8 |
| Attention | 6 to 14 | 41537.6664 | 22.44% | 6 | 8 |
| Connected | 0 to 5 | 71768.2188 | 12.14% | 14 | 12 |
| Connected | 6 to 14 | 67607.6188 | 17.24% | 10 | 12 |

![Baseline and optimized latency](figures/latency_comparison.png)

## Baseline reproduction and interpretation

MLP baseline latency is 28129.6897+0.16*L_init ms, or 28130.6497 ms at input 6. Attention is 53558.1718 ms for every input. The connected baseline at input 9 is 81688.8215 ms. Rounded to two decimals, these reproduce the handout. Appendix A reports every required instance and every proposed metric; complete connected metrics remain in the saved results.

Free downward switching and fixed refresh costs explain the plateaus. MLP drops 4158.36 ms at input 14; Attention and the connected graph each drop 4160.60 ms at input 6. Appendix B reconciles these changes with the actual inserted nodes and an independent formulation. Low-input optimized Attention uses 18 refresh operations versus its baseline's 17 but has lower total latency, because ordinary operators run at cheaper levels. This illustrates why minimizing Bootstrap count alone can fail to minimize modeled latency.


---

## 5 Validation and experimental status

The current validation record contains 13 passing automated test methods. The small CNN is checked by the supplied exhaustive search [3], reproducing 49.4955 ms with one refresh at L_init=L_max=14 and 79.1979 ms with three at 10. This CNN regression uses its own Section 3 cost model and does not serve as a Transformer runtime measurement.

Additional checks cover all baseline evaluations, shared refresh accounting, Bootstrap1 at the level 14 boundary, simultaneous raw and refreshed readers, and rejection of invalid graphs or unsupported cost functions. An independent enumerator searches all six chain types on ten tiny graphs, permits both refresh types at a producer, and matches the MILP optimum. It therefore also tests the dominance reduction independently.

For all 45 saved placements, reconstruction checks retain the original graph, enforce Bootstrap2 eligibility and valid levels, and align incoming levels. Official scores agree with the MILP objective and lower bound within numerical tolerance. Optimal latency is nonincreasing as input level increases. Saved summaries agree with their placement JSON records, and the source hashes match the experiment manifests.

An additional audit re-solves all 45 instances with a discrete-level formulation that tabulates node costs and permits both refresh types at a producer. All objectives match the compact model within 1e-5 ms, with optimal status and gap zero. Both formulations use HiGHS; Appendix B describes the cross-check.

## 6 Scope and remaining optional work

The required experiments in the proposal are complete for this milestone. The connected graph was explicitly optional and has been completed. The optional greedy comparison has not been performed, and no greedy or ablation result is claimed. CP-SAT was an alternative implementation choice; dynamic programming and beam search were conditional fallbacks that the solved MILP did not require.

All latencies are estimates from the assignment's fitted functions. No real CKKS execution, hardware speedup or numerical inference accuracy is measured. Optimality is a floating point MILP certificate under the given affine costs, free Modswitch and constant refresh latency; a different cost model would require reformulation.

## 7 Reproducibility

```text
python -m pip install -r requirements.txt
python solver.py
python solver.py --block combined
python -m unittest discover -s tests -v
python audit_results.py --independent
```

The repository includes all source files, full placed DAGs, levels, chains, CSV/JSON results and audit records. Run make_report.py for figures and build_report.py for this report. Runs used Python 3.14.7, NumPy 2.5.3 and SciPy 1.18.1. The manifests record source SHA-256 hashes.

## References

[1] Team project proposal, October 10, 2026, Topic and Motivation, Proposed Solution, and Evaluation Methodology. [2] Automated Bootstrapping Placement handout, Sections 2 and 4, and supplied dag_builder.py. [3] Supplied dag_solver_example.py, exhaustive CNN reference.


---

## Appendix A Results for every required input level

These tables reuse the stored experiment records. B1 and B2 count ciphertext and pair refreshes; B=B1+B2. Depth is the level cost of the longest original path. Budget and utilization use the definitions in the proposal and handout. Every row has status optimal and solver gap zero.

## MLP

| L_init | Latency ms | B1 | B2 | B | Depth | Budget | Utilization |
|---|---|---|---|---|---|---|---|
| 0 | 26069.9524 | 4 | 4 | 8 | 26 | 108 | 0.240741 |
| 1 | 26069.9524 | 4 | 4 | 8 | 26 | 109 | 0.238532 |
| 2 | 26069.9524 | 4 | 4 | 8 | 26 | 110 | 0.236364 |
| 3 | 26069.9524 | 4 | 4 | 8 | 26 | 111 | 0.234234 |
| 4 | 26069.9524 | 4 | 4 | 8 | 26 | 112 | 0.232143 |
| 5 | 26069.9524 | 4 | 4 | 8 | 26 | 113 | 0.230088 |
| 6 | 26069.9524 | 4 | 4 | 8 | 26 | 114 | 0.228070 |
| 7 | 26069.9524 | 4 | 4 | 8 | 26 | 115 | 0.226087 |
| 8 | 26069.9524 | 4 | 4 | 8 | 26 | 116 | 0.224138 |
| 9 | 26069.9524 | 4 | 4 | 8 | 26 | 117 | 0.222222 |
| 10 | 26069.9524 | 4 | 4 | 8 | 26 | 118 | 0.220339 |
| 11 | 26069.9524 | 4 | 4 | 8 | 26 | 119 | 0.218487 |
| 12 | 26069.9524 | 4 | 4 | 8 | 26 | 120 | 0.216667 |
| 13 | 26069.9524 | 4 | 4 | 8 | 26 | 121 | 0.214876 |
| 14 | 21911.5924 | 0 | 4 | 4 | 26 | 66 | 0.393939 |

## Attention

| L_init | Latency ms | B1 | B2 | B | Depth | Budget | Utilization |
|---|---|---|---|---|---|---|---|
| 0 | 45698.2664 | 10 | 8 | 18 | 62 | 244 | 0.254098 |
| 1 | 45698.2664 | 10 | 8 | 18 | 62 | 245 | 0.253061 |
| 2 | 45698.2664 | 10 | 8 | 18 | 62 | 246 | 0.252033 |
| 3 | 45698.2664 | 10 | 8 | 18 | 62 | 247 | 0.251012 |
| 4 | 45698.2664 | 10 | 8 | 18 | 62 | 248 | 0.250000 |
| 5 | 45698.2664 | 10 | 8 | 18 | 62 | 249 | 0.248996 |
| 6 | 41537.6664 | 6 | 8 | 14 | 62 | 194 | 0.319588 |
| 7 | 41537.6664 | 6 | 8 | 14 | 62 | 195 | 0.317949 |
| 8 | 41537.6664 | 6 | 8 | 14 | 62 | 196 | 0.316327 |
| 9 | 41537.6664 | 6 | 8 | 14 | 62 | 197 | 0.314721 |
| 10 | 41537.6664 | 6 | 8 | 14 | 62 | 198 | 0.313131 |
| 11 | 41537.6664 | 6 | 8 | 14 | 62 | 199 | 0.311558 |
| 12 | 41537.6664 | 6 | 8 | 14 | 62 | 200 | 0.310000 |
| 13 | 41537.6664 | 6 | 8 | 14 | 62 | 201 | 0.308458 |
| 14 | 41537.6664 | 6 | 8 | 14 | 62 | 202 | 0.306931 |

The optional connected graph has B1=14, B2=12, depth=88 and budget=352+L_init for inputs 0 to 5. For inputs 6 to 14 it has B1=10, B2=12, depth=88 and budget=296+L_init. Its utilization is 88 divided by the corresponding budget; its latency is reported in Section 4.


---

## Appendix B Why there is only one latency drop

Inputs are integers; Figure 1 shows every evaluated input. Modswitch costs zero, while a refresh has constant cost and resets its output to 14 or 13. Larger inputs can be switched down to reuse a cheaper working level. This guarantees nonincreasing optimal latency for these input boundaries, but does not require a decrease at every level or several separate drops.

## MLP: a 14-level prefix removes the first refresh

In the saved optimum for inputs 0 to 13, Conj_X_mlp runs at level 0, followed by one shared Bootstrap1 node processing four ciphertexts. The prefix Mul_mask, PCMM3, Mul_affine, GELU and PCMM4 consumes 1+2+1+8+2=14 levels. At input 14, that prefix uses the original input and this shared refresh disappears. The later Bootstrap2 remains. This describes the optimal placements; alternative placements are evaluated by the optimizer, rather than excluded by the path argument alone.

Four B1 ciphertext refreshes save 4*1040.15=4160.60 ms. Running Conjugate at 14 rather than 0 adds 14*0.16=2.24 ms. The net drop is therefore 4158.36 ms, exactly the observed 26069.9524-21911.5924.

## Attention and connected graph: the threshold is 6

The optimal Q/K prefix consumes 2 levels in PCMM1 and 4 in the QK multiplication. At input 6 it can use the original input, removing the shared four-ciphertext Bootstrap1 after X_in_attn. The ordinary operator working levels and later refresh costs stay fixed, so the saving is exactly 4160.60 ms. In the connected optimum X_out_attn is at level 0; the internal MLP input is not the external L_init. Consequently input 14 does not also remove the MLP front refresh in the connected graph.

| Block / input | Ordinary ms | B1 ms | B2 ms | Total ms |
|---|---|---|---|---|
| MLP / 13 | 16736.8324 | 4160.6000 | 5172.5200 | 26069.9524 |
| MLP / 14 | 16739.0724 | 0.0000 | 5172.5200 | 21911.5924 |
| Attention / 5 | 24951.7264 | 10401.5000 | 10345.0400 | 45698.2664 |
| Attention / 6 | 24951.7264 | 6240.9000 | 10345.0400 | 41537.6664 |
| Connected / 5 | 41688.5588 | 14562.1000 | 15517.5600 | 71768.2188 |
| Connected / 6 | 41688.5588 | 10401.5000 | 15517.5600 | 67607.6188 |

## Cross-check and scope of the conclusion

The separate audit uses one-hot input levels and per-edge route/target-level choices with tabulated costs. It permits simultaneous B1 and B2 at a producer and does not use the compact model's affine fitting, big-M constraints or dominance reduction. Both formulations use SciPy/HiGHS, so this checks the formulation rather than a different optimization engine.

All 45 cases reach optimal status with zero reported gap; the maximum absolute objective difference is 0 ms. Node-by-node costs, component totals, threshold changes, certificates and source hashes are included under results/audit/. The original solver and 45 stored compact-model solutions remain unchanged. These checks support the observed curve under the supplied model, without claiming real hardware measurements.
