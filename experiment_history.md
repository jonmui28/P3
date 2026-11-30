# P3 experiment history

## Initial shared-scale Bayesian optimization

Campaign `p3-pilot-v1` used ten Latin hypercube starting points and ten sequential Gaussian-process expected-improvement selections over the fixed synthetic objective on [0,1]². The GP fitted one shared Matérn 5/2 length scale over normalized inputs. The design used starting seed 3107 and policy seed 3017. The starting measurements are retained with the approved charter and experiment configuration.

The best measured response rose from 0.649372 to 0.830400, reached at overall measurement 19 at (u, v) = (0.585389, 0.663252). The analytic maximum was 1.0, yielding a final gap of 0.169600. The final shared scale after refitting on all 20 measurements was 0.06743. On the ten BO-selected points, the mean absolute prediction error was 0.10541 and the root mean squared prediction error was 0.14760.

The analyst and proposer received the observations and GP diagnostics with an empty action list. Their [follow-up proposal](followup/separate-gp-length-scales.md) compares the baseline with a GP that fits a separate length scale for each input. The observed result comes from one starting dataset and one seed.

- P3 setup commit: `7069fcd`
- Factory commit: `18d4896`
- [Experiment issue](https://github.com/jonmui28/P3/issues/1)
- [MLflow summary and GP diagnostics](http://127.0.0.1:5002/#/experiments/4/runs/16617a1072674d64adf0a5ded77e138b)

## Locust replication

Campaign `p3-ssh-replica-v1` used one Locust Slurm CPU job to generate the 10 starting measurements and run the 10 adaptive evaluations. The compute node also fitted the GP and scored the results. The Windows coordinator imported the measurements and diagnostics into shared MLflow.

All 60 recorded values of `u`, `v`, and `y` matched the Windows baseline exactly across the 20 ordered measurements, passing the prespecified absolute tolerance of `1e-6`. Both runs reached a best `y` of **0.8303999008227932** at measurement 19. The maximum difference in the best-so-far trajectories was **0**. The replica tests the same starting design and acquisition seed on a second execution environment.

The local agents proposed a separate test with acquisition seed `3018`, the same recorded starting observations, and 10 new adaptive measurements. That proposal passed review and awaits separate approval.

- [Replica charter](campaigns/p3-ssh-replica-v1.json)
- [Comparison criteria](requests/p3-ssh-replica.md)
- [Factory launcher revision](https://github.com/jonmui28/Agentic-Research-Factory-v2/commit/8ca74b0)
- [Experiment issue](https://github.com/jonmui28/P3/issues/2)
- [MLflow scoring run and replication comparison](http://127.0.0.1:5002/#/experiments/4/runs/efadb318238b4c39a6af41872d29db44)
