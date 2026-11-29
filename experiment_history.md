# P3 experiment history

## Initial shared-scale Bayesian optimization

Campaign `p3-pilot-v1` used ten Latin hypercube starting points and ten sequential Gaussian-process expected-improvement selections over the fixed synthetic objective on [0,1]². The GP fitted one shared Matérn 5/2 length scale over normalized inputs. The design used starting seed 3107 and policy seed 3017. The starting measurements are retained with the approved charter and experiment configuration.

The best measured response rose from 0.649372 to 0.830400, reached at overall measurement 19 at (u, v) = (0.585389, 0.663252). The analytic maximum was 1.0, yielding a final gap of 0.169600. The final shared scale after refitting on all 20 measurements was 0.06743. On the ten BO-selected points, the mean absolute prediction error was 0.10541 and the root mean squared prediction error was 0.14760.

The analyst and proposer received the observations and GP diagnostics with an empty action list. Their [follow-up proposal](followup/separate-gp-length-scales.md) compares the baseline with a GP that fits a separate length scale for each input. The observed result comes from one starting dataset and one seed.

- P3 setup commit: `7069fcd`
- Factory commit: `18d4896`
- [Experiment issue](https://github.com/jonmui28/P3/issues/1)
- [MLflow summary and GP diagnostics](http://127.0.0.1:5002/#/experiments/4/runs/16617a1072674d64adf0a5ded77e138b)
