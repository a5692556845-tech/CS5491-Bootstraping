# CS5491: Automated Bootstrapping Placement

Jinhong HUANG (72655957), Haoran CHEN (72655797), Qi ZHANG (72655379).

**Final submission:** use [`final_submission/`](final_submission/).

- [Final report PDF](final_submission/Final_Report.pdf): four main-content pages plus references.
- [Editable Overleaf project](final_submission/Final_Report_Overleaf.zip): XeLaTeX, `main.tex`.
- [Report source files](final_submission/report_source/).
- [Setup, exact reproduction commands and expected outputs](final_submission/README.md).
- [All 45 placements and metrics](final_submission/results/).
- [Exact optimality certificates](final_submission/optimality_proof/).

```bash
cd final_submission
python -m pip install -r requirements.txt
python solver.py
python solver.py --block combined
python audit_results.py --independent
python -m unittest discover -s tests -v
python optimality_proof/prove_optimality.py --verify-only
```

All 45 supplied cases have feasible placements with matching exact lower bounds.
Results concern the course's estimated-latency model, not measured FHE runtime.
Original course material retains its provenance in `final_submission/NOTICE.md`.

Earlier milestone material remains in `automated_bootstrapping_placement/`;
the final report's complete reproduction workflow is in `final_submission/`.
The exact graded commit is provided with the Canvas submission.
