# Initial P3 protocol

Collect 10 seeded Latin hypercube observations on the unit square and pass them
in recorded order to the factory. Run 10 sequential expected improvement steps.
Use one shared fitted Matérn 5/2 length scale. Keep the same simulator throughout.
Record observed responses, GP predictions and uncertainty, acquisition choices,
and prediction errors. Review the recorded evidence after this initial budget.

Use Python random.Random(3107) to shuffle ten strata independently by
coordinate. In generated point order draw one uniform jitter per coordinate.
For BO, step s uses random.Random(3017 + s) to draw 2048 candidate points
in sequence. Discard candidates within 1e-6 normalized distance of observations.
Use expected improvement with a margin equal to 0.01 times the greater of the
observed population standard deviation and 1e-6. Resolve ties by candidate
order. For the GP, initialize scale at 1, fit one scale in [0.02, 2],
fix white noise at 1e-8 and diagonal regularization at 1e-10, and use unit
standardization scale for constant responses. Record versions in environment.json.

Calculate prediction errors only on the points selected by BO. Summarize
their mean absolute error and root mean squared error, then refit once on
the full recorded history without taking another measurement. Report the
earliest maximizer of the measured response in case of a tie.
