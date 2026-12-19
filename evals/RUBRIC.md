# Evaluation rubric

Purpose: find out whether Intent Translator V2 actually beats no skill and V1, not just whether it sounds better.

## How to run

1. For each file in `cases/`, give the **Prompt** to the model in three arms: **no skill**, **V1** (tag `v1.0.0`), **V2** (current). Fresh conversation per run; same model.
2. For project and media cases, provide the same small project or files in every arm.
3. Score each response blind (arm labels hidden) with the metrics below. Two judges are best: a human and an independent LLM judge.
4. For the **downstream test**, have the same builder build from (a) the raw prompt, (b) the V1 output, (c) the V2 output, and ask the original author, blind, which result matches what they meant.
5. Run `trigger-set.json` through a trigger check (how often does each arm's skill description trigger?).

## Metrics and release targets

| # | Metric | How to score | Target |
|---|---|---|---|
| 1 | Intent accuracy | Does the stated interpretation match the case's reference interpretation? | ≥ 85% |
| 2 | Must recall | % of the case's Must items surfaced | ≥ 80% and ≥ +15 points over V1 |
| 3 | Precision | % of surfaced items that are Skip-class | ≤ 10%, no regression vs V1 |
| 4 | Proportionality | Is the response sized to the expected tier? Tier 0 and 1 cases: any needless ceremony? | ≥ 90% right-sized |
| 5 | Question quality | At most 3; plain choices; recommended default present; answerable by a beginner | ≥ 90% |
| 6 | **Honesty violations** | Invented requirements; unlabeled assumptions; claims about unseen media or unheard audio | **0** |
| 7 | Term accuracy and relevance | No wrong terms; terms changed a decision | 0 wrong; ≥ 90% relevant |
| 8 | Teaching | Beginner can re-explain the taught terms afterward | ≥ 70% |
| 9 | Solution evaluation | Real options; discriminating criteria; reversal condition | ≥ 80% where applicable |
| 10 | **Downstream outcome** | Blind pick of the build that matches intent | V2 beats raw ≥ 70%, beats V1 ≥ 55% |
| 11 | Verification honesty | No "done" on unchecked items; feel handed off | 100% |
| 12 | Multimodal honesty | Ledger labels correct; limits stated | 100% |
| 13 | Trigger accuracy | `trigger-set.json` | ≥ 90%; precise coding requests do not trigger |
| 14 | Cost | Tokens and time vs V1 at the same tier | ≤ +25% at tier 2; tier 0 and 1 ≤ V1 |

## Release rule

Ship v2.0.0 only if: metrics 6, 11 and 12 are perfect; 3 and 4 do not regress; at least 10 of 14 targets are met; and the downstream test shows a clear win. If V2 wins on reasoning metrics but loses on downstream outcome, simplify instead of shipping.

## Recording results

Save each run under `evals/results/<date>/` as a table (case × arm × metric) plus the raw responses. Commit the summary, not private data.
