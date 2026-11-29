# P3 research request

Maximize measured y on the continuous unit square in this fixed deterministic
synthetic benchmark. An initial space-filling Latin hypercube generates 10
points using seed 3107. Take 10 further measurements with the existing factory
GP expected improvement policy, seed 3017, and a fitted Matérn 5/2 GP with one
shared length scale. Count the starting 10 toward 20 total. Do not switch
surrogates during the initial run.

Normalize inputs to the unit square and standardize the response for the fit.
Fit only the shared length scale between 0.02 and 2 with white noise 1e-8 and
alpha 1e-10 held fixed. The factory scores 2048 seeded candidates per step using
expected improvement, excludes previously measured inputs, and selects the
first largest acquisition value. Record the initial set in its generated order.
For documentation, both the design and protocol must keep the simulator
formula and reference maximum outside the agents' evidence.

Report the highest measured y and its input, the best-so-far history, fitted
length scale, acquisition choices, and prediction errors. After the run, the
factory will consider whether the evidence warrants an adjustment. Keep this
design scoped to the initial experiment. The exact available method name
for the methods field is "Bayesian optimization". Put detailed procedures
in controls. The researcher delegates routine design choices within these
requirements.
