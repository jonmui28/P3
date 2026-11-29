# P3 fixed-objective Bayesian optimization

The initial campaign uses ten Latin hypercube observations followed by ten
sequential GP expected improvement steps with one shared fitted length scale.
The measurement operation is fixed. Analysis agents receive the observed
inputs, outputs, and model diagnostics. The simulator and reference score are
outside their evidence.

Campaign results and model diagnostics go to the shared P3 MLflow experiment.
A separate proposal and review can recommend a follow-up for researcher
approval.
