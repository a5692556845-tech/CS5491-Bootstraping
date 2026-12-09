CS5491 exact optimality certificates (separate supplementary files)

Read PROOF_zh.html for the original-problem-to-LP argument and weak-duality
proof. There are 30 mandatory cases (MLP and Attention, each L_init=0..14)
and 15 optional Connected cases. The output level is unrestricted.

All placements are complete physical DAGs and are rescored with the original
dag_builder.py. Their decimal costs are summed exactly in 0.0001 ms units.
Every lower-bound certificate is checked by exact rational arithmetic.

Install: python -m pip install -r requirements.txt
Verify WITHOUT optimization: python prove_optimality.py --verify-only
Regenerate certificates: python prove_optimality.py

Generation calls scipy.optimize.linprog; verify-only does not call an optimizer.
The verifier still imports NumPy/SciPy to rebuild the sparse-model data.
It checks source/model/placement hashes, exact dual signs and inequalities,
physical placement feasibility and matching lower/upper bounds.

The claim is global optimality for the assignment's printed decimal latency
model, not unique placement or optimal measured latency of arbitrary FHE jobs.
Source code correctness and the stated model-soundness argument remain part
of the proof. The certificate is not a formally verified end-to-end compiler.

Files are newly generated here. Previous project files were not edited.
