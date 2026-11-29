# Proposed comparison of GP length-scale fits

The results analyst, next-step proposer, experimental designer, and plan reviewer worked from the observed evidence. The designer and reviewer completed one of three available passes. The proposal awaits researcher approval and requires a per-input length-scale fitting mode in the framework.

Two early observations had u near 0.524. The response was 0.694435 at v = 0.660928 and 0.242293 at v = 0.710659. The GP overpredicted the lower response by 0.372694. Its fitted shared scale dropped from 0.1644 to 0.0408 at the next refit. This pair motivates testing whether the GP benefits from modeling different sensitivity across input directions.

Reuse the ten recorded starting points. Hold the simulator, normalized input space, Matérn 5/2 kernel, noise settings, expected-improvement acquisition, policy seed 3017, and sequence of 2,048-candidate pools fixed. Fit a separate length scale for u and v within the original bounds of 0.02 to 2.0. Take ten new sequential measurements, fitting each GP on the starting points and the observations collected in this comparison.

Compare the best observed response at each matched measurement count and after twenty total observations. Record both fitted scales and the prediction error before each refit. A result from this matched pair applies to this start and seed. [Baseline experiment](../experiment_history.md)
