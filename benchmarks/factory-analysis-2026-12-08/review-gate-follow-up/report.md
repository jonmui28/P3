# v3 analysis review follow-up

December 8, 2026

The revised v3 workflow let sound analyses proceed while retaining the ability
to detect and correct the planted errors. Both reviewers found every planted
error in this small evaluation. The improvement was in what the factory did
with the review.

| Outcome on the frozen reviewer challenges | Previous v3 | Revised v3 |
| --- | ---: | ---: |
| Planted errors identified with a concrete correction | 4/4 | 4/4 |
| Sound analyses accepted by the reviewer | 4/4 | 4/4 |
| Sound analyses passed by the validator | 1/4 | 4/4 |
| Revised analyses that fixed the planted error | 4/4 | 4/4 |
| Corrected analyses passed after the second review | 1/4 | 4/4 |

The earlier gate blocked three sound drafts and three sound corrections solely
because the reviewer answered `accept` and listed scientific questions that
the evidence left open. The revised gate allows an accepted review to keep
those questions. A revision still needs a concrete requested change, and
acceptance still requires resolving any material analysis defect.

## Original replay cases

| Outcome across two repeats of each of five cases | Previous v3 | Revised v3 |
| --- | ---: | ---: |
| Runs reaching an advisory decision | 2/10 | 10/10 |
| Runs blocked before a decision | 8/10 | 0/10 |
| Final analyses earning full rubric credit | 9/10 | 10/10 |
| Advisory decisions with a sound rationale | 2/10 | 9/10 |

Revised v3 chose the rubric’s preferred action in nine runs. The other run
gave a justified stop because the budget case asked only about the observed
seeds and the two checkpoints already answered that question. One preferred
action came with a garbled release-threshold sentence in its rationale. The
underlying classifier analysis correctly reported two additional correct
classifications against six required. This is a remaining weakness in the
proposer’s explanation and was counted against decision quality.

## Design and limits

- The eight challenges and answer key were frozen before the product edits.
  Each of four synthetic domains contributed a sound draft and one with a
  planted defect: an exposure-rate calculation, a causal confound, a
  missing-outcome inference, or a wrong citation. The reviewer received the
  evidence and draft analysis. The answer key was used only for grading.
- Baseline and revised v3 used the saved earlier and current source snapshots,
  respectively, with the same Codex model (`gpt-6.2-astra`) and high reasoning
  effort. There was one run per review challenge per version. The regression
  comparison reuses the earlier two-repeat baseline and reruns the same
  frozen replay evidence twice with revised v3.
- These are synthetic factory tests, with zero P3 or P5 measurements. The
  results show greater reliability in this evaluation. Eight reviewer
  challenges are too few to estimate error rates in research generally.

[Original benchmark](../report.md) · [Complete inputs, scores, and model results](results.json)
