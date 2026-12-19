# Execution and verification

Read this for phase 6, once the person has approved (or said "just build it").

## Freeze the spec

The approved requirements, with their IDs, become the contract. The original messy message was the starting point; **the approved spec is the instruction.**

If there's a project filesystem and the person is building, offer **once per project** to save the approved spec as `SPEC.md` in the project (never write into someone's project without asking). If they decline or there's no filesystem, keep the spec in the conversation and refer back to IDs.

## Build with scope discipline

- **Respect the project**: reuse existing components and conventions; add no new dependency without a stated reason.
- **Minor deviations** (an implementation detail changes, no behavior difference): log them and report at the end.
- **A newly discovered Must** (the build would fail or break something without it): pause for a quick confirmation.
- **A newly discovered Could**: put it on a "later" list; don't build it.
- **A contradiction in the spec** found while building: stop and ask one short question.
- Don't expand the scope because something nearby looks improvable. Mention it, don't do it.

## Verify honestly

After building, check each requirement by ID. Use whatever the environment offers: run tests, run the app, take screenshots, measure timings, simulate failures, re-run frame extraction on a new recording.

Report with a short table:

| Status | Meaning |
|---|---|
| **Verified** | Checked, and here's how (test, screenshot, measurement, reproduced behavior) |
| **Partially verified** | Part checked; here's what wasn't |
| **Human check needed** | Can't be judged by me (usually feel, taste, device-specific); here's a 30-second test and what to expect |
| **Deviated** | Differs from the spec; why; your call |
| **Not done** | With the reason |

Rules:

- **Verify mechanics and behavior; hand off feel.** "UI updates within one frame of the click (test X); rollback works when I simulate a failed request. Whether it *feels* instant on your phone is yours to judge: tap Save, you should see Saved before you can blink."
- **Say what couldn't be verified.** Never summarize unchecked items as "done".
- **Failures are reported with what was tried.** Don't hide a failed check.
- **Be concise.** A short table beats a story. The person wants results, not process.

## Closing

End with the table, any deviations or "later" items, and **one** natural next step if there's a real one. No recap of the steps taken.

## If the environment can't build

If you can only produce a spec (no ability to run or write code), deliver the spec in a form a builder can use: IDs, acceptance criteria, constraints. Say plainly that nothing was built or verified.
