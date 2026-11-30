# Reproduce the initial P3 campaign on Locust

Use one CPU job on Locust to reproduce the original Windows campaign against the same deterministic simulator. Generate and evaluate all 10 starting points on the worker with seed 3107. Run 10 shared-scale GP expected-improvement iterations with seed 3017 using the existing P3 protocol. Score the completed campaign on the worker. Stop if a required measurement fails. The 20-measurement budget includes failed attempts.

Use `p3-pilot-v1` as the reference. Its original ordered trajectory is the `campaign_summary/measurements.csv` artifact in MLflow run `16617a1072674d64adf0a5ded77e138b`. The reference used Python 3.11.18, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and MLflow 3.18.0. Capture Locust's runtime versions and Slurm job ID. [P3 protocol](../protocol.md) · [Windows environment](../environment.json)

From Windows, compare the ordered `u`, `v`, and `y` values at each of the 20 matched steps using absolute tolerance `1e-6`. Report the first divergence, the absolute difference in final best observed `y`, and the maximum difference in best-so-far trajectories. Identical best values can arise from different measurement sequences.

This charter authorizes the replica only. Analysis and review of any new optimization method take place on Windows after the result import.
