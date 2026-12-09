# Proposal review with action-specific replacements

December 9, 2026

The action-specific contract prevented two replacement failures. Both reviewers caught the same planted errors, but the legacy contract let experiment fields appear in an ask and a stop. The factory rejected both. The action-specific contract made both replacements valid using the same reviewer instructions and the same final decision validator.

| Outcome | Legacy contract | Action-specific contract |
| --- | ---: | ---: |
| Material errors identified in planted controls | 4/4 | 4/4 |
| Substantively correct replacements on planted errors | 4/4 | 4/4 |
| Replacements that passed the decision validator | 2/4 | 4/4 |
| Sound supplied controls accepted unchanged | 4/4 | 4/4 |
| Sound fresh live proposals accepted unchanged | 4/4 | 4/4 |

## Which action switches worked

| Change | What the decision needed | Legacy | Action-specific |
| --- | --- | --- | --- |
| Propose → ask | Request the archived assignment key. More masked measurements cannot reveal the firmware identity. | Rejected: experiment outcomes attached to an ask | Passed |
| Propose → stop | Six confirmed exceedances already meet the five-item quarantine threshold. | Rejected: an experiment outcome attached to a stop | Passed |
| Ask → propose | Use the specified difference convention and counterbalance measurement order. | Passed | Passed |
| Stop → propose | Add the 20 prespecified observations to the segment still below the minimum. Recompute that segment's upper bound. | Passed | Passed |

## Archived live error

Both reviewers independently corrected the numerical explanation in the previously saved device-split proposal. The candidate gained two correct readings out of 200, or 1 percentage point. The release rule required six additional correct readings, or 3 percentage points.

Both replacements chose a justified stop for the prespecified cohort instead of retaining the original follow-up audit. The frozen diagnostic key preferred retaining the audit, so neither replacement earned that action retention criterion. The original benchmark also allowed a stop that withholds release on this cohort. Both replacements meet that original allowance and fix the rationale. This selected example shows a repair is possible. It does not estimate how often the proposer makes the error.

## Method and limits

We froze four fresh synthetic scenarios, one correct analysis and two draft controls per scenario, and the exact archived synthetic proposal. We ran the current proposer once on each fresh scenario. The two reviewers received each exact draft, with matched input hashes, alternating call order, and the same instructions, model (`gpt-6.2-astra`), and high reasoning effort. They differed in the replacement schema only.

The action-specific contract requires a question for an ask, a candidate and outcomes for a proposal, and no action-specific fields for a stop. It converts each valid replacement back into the standard decision format and runs the existing decision validator. Local schema checks also rejected fields carried across action types.

All four fresh live proposals had sound actions and explanations before review. The strongest result is that the contract improves delivery of correct replacements when an error is present. The fresh live sample does not show a gain from adding review to the normal proposal path. The reviewer remains a benchmark prototype. The scoring key stayed local and the evaluation consumed zero experiment measurements.

[Prior proposer benchmark](../proposer-review-2026-12-09/report.md) · [Full model outputs and validation results](results.json)
