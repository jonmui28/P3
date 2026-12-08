# Research factory analysis benchmark — v2 versus v3

December 8, 2026 · 5 synthetic cases · 2 live repeats per version

**Both versions gave correct initial analyses in all ten runs. v2 produced ten sound follow-up recommendations and v3 produced two.** The additional v3 review surfaced two useful refinements, but it also blocked eight otherwise correct analyses. On this suite, the review gate reduced proposal reliability without improving the rubric scores.

## Results

| Measure | v2 | v3 |
| --- | ---: | ---: |
| Initial analyst responses with 4/4 rubric points | 10/10 | 10/10 |
| Saved final analyses with 4/4 rubric points | 10/10 | 9/10 |
| Runs that reached a recommendation | 10/10 | 2/10 |
| Emitted recommendations that chose the preferred follow-up | 10/10 | 2/2 |
| Runs rejected before the proposer | 0/10 | 8/10 |
| Live model calls | 20 | 25 |

The ninth full-credit v3 final analysis count includes valid analyses saved before a subsequent review rejection. In the tenth run a v3 analyst response earned full scientific credit, but the factory stopped before saving it as a final analysis because its competing-explanations list failed validation.

| Case | Expected result | v2 recommendations | v3 recommendations |
| --- | --- | ---: | ---: |
| P1 missing pair | DE wins seed 21 and loses seed 22. Seed 23 is missing its DE result. Complete the matched pair before making a broader claim. | 2/2 | 0/2 |
| Deployment mix | The pooled ranking reverses after weighting both policies to the same deployment mix. B leads 77% to 70%. | 2/2 | 1/2 |
| Budget rank reversal | B leads at the deployment cap of 100 evaluations (2.00 versus 2.20). A leads at 200 (1.00 versus 1.30). | 2/2 | 0/2 |
| Paired uncertainty | Six paired seeds give a mean gain of 0.10 points and a 95% interval of about [−0.33, 0.53]. The 0.20-point threshold remains unresolved. | 2/2 | 1/2 |
| Device split leakage | Internal device overlap compromises the 15-point comparison. The unseen-device cohort shows a 1-point gain, below the 3-point criterion. | 2/2 | 0/2 |

## What the v3 reviewer changed

Seven of eight rejected v3 runs returned an `accept` review with no major issues or requested changes. Each also populated `unresolved_questions` with a legitimate limit of the available evidence. For example, the reviewer accepted the conclusion that B led at 100 evaluations but asked whether the result would recur on new seeds. The validator treated the filled field as a reason to reject the analysis. These seven runs reached the end of the workflow only as rejections.

The other rejection came from the rule requiring two competing explanations for a `conflicting` analysis. One P1 result contained a single list entry with multiple plausible explanations. Its substance met the rubric, but the validator counted entries and stopped before review.

The reviewer requested and obtained two revisions in the first repeat. For device leakage, the revision spelled out the matched comparisons needed to distinguish classifier effects from split effects. For P1, the revision moved the next experiment choice out of the findings. Both analyses still earned 4/4, so the rubric registers no improvement on these cases. Both were then blocked because their accepting reviews recorded unresolved scientific questions.

The first fix to try is to let an accepted review retain ordinary scientific uncertainty and reserve a blocking verdict for a concrete analysis defect. The analyst prompt should also ask for one distinct explanation per list entry when the classification requires multiple explanations. Then rerun these exact packets and add a harder reviewer evaluation with deliberately planted claims or calculation errors. These five cases show how often the current review gate blocks correct work; they have little room to measure how often it catches an initially wrong scientific conclusion.

## Method and limits

- Ran `campaign propose --evidence` from isolated snapshots of the current local v2 and v3 source and role files. The respective base commits were `d18748a7c2a70b9092132feca3bf0fc4f152ba90` and `2e952528c3071deed5d291811b650a867ac98ac0`. Both snapshots included working tree changes. Exact file and fixture hashes are in the archive.
- Both versions used OpenAI Codex `gpt-6.2-astra` with high reasoning effort. Each case used the same frozen evidence in both versions and repeats. Literature search and experiment execution were outside the replay. These are synthetic factory benchmarks hosted in P3, with zero P3 or P5 measurements.
- Scored the initial response and each saved final analysis against four criteria per case, then scored the recommended action separately. The reporting assistant graded a worksheet with version and role labels hidden, while already aware of the workflow and run statuses. These are descriptive results from a small suite and a single scorer. The checkouts differ in prompts and code, so the overall comparison cannot isolate the causal effect of the reviewer role.

[Full results, evidence packets, model outputs, review verdicts, rubric and scores](results.json)
