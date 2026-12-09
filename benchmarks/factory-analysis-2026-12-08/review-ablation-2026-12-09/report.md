# Analysis review ablation on fresh scenarios

December 9, 2026

Both v3 reviewer prompts identified all eight planted errors across the new
scenarios, and the shared analyst corrected all eight with either prompt's
feedback. The two prompts tied on error detection here. The revised validator
made the difference in whether accepted analyses could proceed.

## Prompt comparison

| Outcome | Old reviewer prompt | New reviewer prompt |
| --- | ---: | ---: |
| Planted errors identified with a concrete correction | 8/8 | 8/8 |
| Planted errors fixed in the revised draft | 8/8 | 8/8 |
| Drafts labeled sound that received an acceptance | 7/8 | 7/8 |
| Acceptances with open scientific questions | 3/7 | 7/7 |

Each prompt caught both examples in every error family. Examples included
using total time to calculate overall speed, preserving a randomized
causal result while removing a claim about an unmeasured mechanism,
recognizing that missing outcomes can leave a ranking either settled or
unsettled, and finding a citation that supports only half of a compound claim.

Both prompts requested revision on the same control we had labeled sound.
Its high-load temperature and citation were correct. Its reference to
“other loads” was ambiguous because a low-load measurement was present.
Both reviewers asked to add the contrast and clarify that the uncertainty
concerned untested loads. The table preserves the frozen label. Excluding
that one ambiguous control, both prompts accepted all seven remaining sound
drafts. The original score and the sensitivity result give the same
comparison between prompts.

## Validator comparison

The cells count how many of the eight drafts labeled sound made it through
both review and validation. Each validator received the same saved model
replies for a given prompt.

| Reviewer prompt | Old validator | Revised validator |
| --- | ---: | ---: |
| Old prompt | 4/8 | 7/8 |
| New prompt | 0/8 | 7/8 |

The old validator rejected ten accepted replies solely because they recorded
open scientific questions. The revised validator allowed all ten through.
Both validators preserved all sixteen requests to correct a planted error
across the two prompts. Neither validator turned a revision request into an
acceptance.

## Method and limits

We froze sixteen synthetic drafts and the grading key before running the
test. There were two independent scenarios per error family, each with one
sound draft and one deliberately flawed draft. The two role environments
differed only in the reviewer role file. Both used the same Codex model
(`gpt-6.2-astra`), high reasoning effort, factory code, and analyst role.
Input hashes matched for every paired first review. Review and revision
quality were graded manually, and each validator consumed the exact same
saved first review replies. The grading key stayed local.

The sample can establish what happened on these fresh variants. It includes
only eight planted errors and one call per prompt per draft, so it cannot
estimate how frequently either prompt misses an error or establish that one
prompt is generally better. These were synthetic replays with zero
experiment measurements.

[Previous review-gate evaluation](../review-gate-follow-up/report.md) ·
[Full model replies and validator outcomes](results.json)
