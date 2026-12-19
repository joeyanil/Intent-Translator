# Evaluation: Deciding between approaches

Read this for phase 4. Run it **only when at least two approaches differ materially** in cost, risk or result. If one approach is clearly right, recommend it and move on; comparing strawmen is theatre.

## The procedure

1. **Restate the real problem** (from diagnosis).
2. **Separate the layers.** Is the underlying operation the problem, the feedback about it, or both? Perceived and actual performance are different problems with different fixes. Likewise for quality: is the thing wrong, or just unclear?
3. **List two or three real options**, each one something a competent professional would actually consider.
4. **Choose the discriminating criteria.** From the full list below, pick the **at most three** where the options genuinely differ for *this* problem. Ignore the rest; mentioning criteria that don't discriminate is padding.
5. **Recommend one in a sentence**, then state **the condition that would change the recommendation**.
6. **Mark who owns the decision.** Technical choices the skill recommends. Taste, scope, brand, audience and risk appetite belong to the person: present those as choices and don't decide.

## Criteria menu (select, don't recite)

Correctness, reliability, security, accessibility, user experience, performance (actual or perceived), complexity, maintainability, scalability, fit with the existing architecture, implementation cost and time, reversibility.

A useful heuristic for picking: ask "if I chose wrong, what would hurt most?" That is usually the discriminating criterion.

## Output shape

Short. Tier 2 usually needs a sentence or a three-row table; tier 3 uses the decision register (`core/specs.md`).

```
Options:  A feedback only  |  B optimistic update  |  C faster endpoint
Deciding factors: consequence of failure, complexity, how fast it feels
Recommendation: A + B. Failure here is rare and reversible.
Would change if: a failed save could lose money or irreversible data (then A only).
```

## Worked reasoning: a slow interaction

Three fixes address three different problems:

- **Optimize the operation** (make it actually faster): right if the underlying work is genuinely slow *and* worth speeding up. Often the most expensive option.
- **Immediate feedback** (disabled state, spinner, label change): right if the problem is silence, not speed. Cheap and honest.
- **Optimistic update** (show success first, confirm after): right if failure is rare and cheap to reverse. Wrong for payments, bookings, deletions.

Evaluation asks which problem is actually present. If measurement shows a 0.9 s delay with no response, that's mostly a feedback problem; speeding the endpoint is a separate, optional task. Say which is which.

## Common traps

- **"Scalable" as a reflex.** Choose scale-ready architecture only when the stated load needs it, and say what load would justify it.
- **Trendy over fit.** A new framework or pattern needs a reason tied to this project.
- **Comparing more than three options.** Pick the real contenders.
- **Hiding the person's decisions inside technical ones.** If an option changes the experience, it's the person's choice.
- **False precision.** Starting values (durations, sizes, limits) are defaults to tune; label them as such.

## When evidence is missing

If the best option depends on a fact you can't find (is the delay network or rendering? how many users?), either **inspect** to find it, **ask** in plain words with a default, or recommend the option that is **robust to both answers** and say so.
