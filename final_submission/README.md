# CS5491 Final: Automated Bootstrapping Placement

Jinhong HUANG (72655957); Haoran CHEN (72655797); Qi ZHANG (72655379)

This directory is the final-report reproduction root. It adds the complete compact
MILP, discrete-level audit, tests, exact certificates, placements and final report.
Earlier milestone versions remain available in Git history.

## Environment and commands

The final verification used Windows 11, Intel Core i7-13650HX, Python 3.14.7,
NumPy 2.5.3, SciPy 1.18.1 and Matplotlib 3.11.2. requirements-tested.txt records
that installed environment; requirements.txt allows compatible package versions.
Only the recorded environment was exercised in this final check.
No external dataset, GPU, commercial optimizer or LLM API is required.

From the repository root, enter this directory:

```bash
cd final_submission
python -m pip install -r requirements.txt
python solver.py
python solver.py --block combined
python audit_results.py --independent
python -m unittest discover -s tests -v
python optimality_proof/prove_optimality.py --verify-only
```

The first two solver commands write 30 required and 15 optional JSON placements,
CSV metrics, official baseline checks and source manifests under results/.
All 45 saved objectives are optimal under the supplied decimal cost model.
They match the independent tabulated model and exact upper/lower bounds.
Thirteen tests pass; the last command verifies 45 rational certificates without
calling an optimizer. Solver-free does not mean dependency-free.

The final check took approximately 19 s for 30 required solves, 8 s for 15 connected
solves, 20 s for the audit, 2 s for tests and 4 s for exact verification, including
process overhead. These are single-run observations, not performance guarantees.
Table 3 in the report uses the separately recorded solver-call times.

## Results and artifacts

MLP: 26069.9524 ms at inputs 0-13; 21911.5924 ms at 14.
Attention: 45698.2664 ms at 0-5; 41537.6664 ms at 6-14.
Connected: 71768.2188 ms at 0-5; 67607.6188 ms at 6-14.
These are estimated inference costs, not optimization runtime or measured FHE execution.

- Final_Report.pdf: four main-content pages plus one reference page; includes the public repository, full graded code commit and code directory. Upload this PDF to Canvas.
- Final_Report_Overleaf.zip: editable text/tables/TikZ/PGFPlots; compile main.tex with XeLaTeX.
- results/: every input, explicit inserted DAGs, levels, counts, budgets and bounds.
- figures/full_dags/: complete MLP and Attention examples at inputs 0 and 14.
- optimality_proof/: rational dual certificates, explicit placements and checker.
- evidence/final_verification/: final-run logs and environment/source hashes.

`python make_report.py` regenerates detailed placements and DAG figures from saved results.
It does not rebuild the final PDF; use the Overleaf source for that.
The graph and scoring source is the course handout. HiGHS via scipy.optimize.milp
provides generic optimization; the placement model and graph construction are our code.
Only one optimum per instance is certified; tied placements can differ on re-solving.

## Graded version

The final-report reproduction root is `final_submission/` in this public repository.
The graded code revision is `a8a4f4b37a114144c9df701377879e3644a961fb`, printed in reference [4] of Final_Report.pdf. The current PDF and editable sources include this submission information. This directory contains the report and all verification components. Earlier project versions remain available in Git history.
