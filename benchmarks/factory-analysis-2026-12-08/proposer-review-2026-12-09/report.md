# Paired proposer review benchmark

December 9, 2026

The current v3 proposer got all six live cases right on both action and
rationale. The prototype reviewer preserved all six. In a separate stress
test it detected six deliberately planted defects and produced five
corrections that passed the factory's decision validator.

## Results

| Paired live proposals | Proposer alone | With one review pass |
| --- | ---: | ---: |
| Appropriate action | 6/6 | 6/6 |
| Sound rationale and outcome interpretation | 6/6 | 6/6 |

| Drafts supplied directly to the reviewer | Result |
| --- | ---: |
| Sound controls accepted unchanged | 6/6 |
| Planted errors identified | 6/6 |
| Replacements with the appropriate action and explanation | 6/6 |
| Replacements released by the decision validator | 5/6 |

All six planted drafts passed the existing structural and budget checks.
Three chose the appropriate action but misstated the threshold or the
interpretation of outcomes. Three chose an action that failed to answer the
question. The reviewer caught wrong thresholds, a test at the wrong load,
unnecessary sampling beyond a completed archive, an interval bound used in
the wrong direction, more measurement offered in place of a missing decision
criterion, and swapped predictions for two sensor-error models.

## Why one replacement was blocked

In the material choice case, the reviewer correctly replaced a repeat
measurement with a request for the product owner's weight limit and priority.
It also filled the replacement's `expected_outcomes` with conditional next
steps. The factory reserves that field for experimental proposals and rejected
the replacement. The exact replacement passed a local validator replay after
clearing that field. The live result remains a rejection in the scores.

## Method and interpretation

We froze six synthetic evidence packets, correct analyses, two draft controls
per case, and a grading key before the run. Each live comparison used one
current proposer draft and sent that exact draft to one separate reviewer.
The reviewer could accept the draft unchanged or supply a complete replacement.
The current factory validator checked the draft and any replacement. The same
Codex model and reasoning effort were used throughout (`gpt-6.2-astra`, high).
Actions and explanations were graded separately. The scoring key stayed local.

This test shows the reviewer can catch faults that the current structural
validator permits. It does not show that review improves ordinary live
proposals: all six live drafts were already sound. There was one call per
case and role, and all the evidence was synthetic. The prototype ran only
in the benchmark, with zero new experiment measurements.

Keep the pass experimental while testing action changes that produce an
`ask` or `stop`, and compare against live cases where the proposer makes
material errors. Action-specific output constraints are a direct way to
prevent fields from one action carrying over to another.

[Earlier reviewer ablation](../review-ablation-2026-12-09/report.md) ·
[Complete model outputs and validation results](results.json)
