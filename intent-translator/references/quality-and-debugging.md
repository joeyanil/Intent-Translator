# Quality and Debugging Vocabulary and Judgment

For "it sometimes breaks", "it worked yesterday", "how do I know it works", and bug reports from people who can't read the code. The core skill is turning a **story of a symptom** into a **reproducible case**. Without that, any fix is a guess.

## Contents
- Decoding the complaint
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the complaint

| They say | Often means | Term and plain explanation |
|---|---|---|
| "it sometimes breaks" | Intermittent failure | **Flaky / intermittent bug**: depends on timing, data or environment; needs more evidence to reproduce |
| "it worked yesterday" | A change broke it | **Regression**: something that used to work stopped; find what changed (version history helps) |
| "it only breaks for some people" | Environment or data difference | **Environment-specific bug**: browser, device, account, region, data shape |
| "it crashes" | Unhandled error | **Exception / crash**: the program hit a case it didn't handle; the error message and location are the clue |
| "it does nothing" | Silent failure | **Swallowed error**: the failure happened but nobody was told |
| "how do I know it works?" | Wants confidence | **Tests** (automatic checks), **acceptance criteria** (what "works" means) |
| "fix one thing, another breaks" | Hidden coupling | **Regression risk**, missing tests, tangled code |
| "works on my machine" | Environment mismatch | **Environment parity**: same versions and settings everywhere |

## Concept cards

### Reproduction case
Phrases:     "sometimes", "random", "I can't explain it"
What:        the shortest, repeatable set of steps that triggers the problem
Use when:    always, before attempting a fix
Avoid when:  never skip; if impossible, say so and add logging to catch the next occurrence
Needs:       exact steps, starting state, expected vs actual, environment details
Cost:        time up front; saves far more later
Verify:      someone else can follow the steps and see the same problem
Related:     flaky bug, logging

### Automated tests (unit / integration / end-to-end)
Phrases:     "make sure it keeps working", "stop breaking things"
What:        scripts that check behavior automatically
Use when:    logic is non-trivial, money or data is involved, or the same bug could return
Avoid when:  a throwaway prototype; or testing implementation details that change constantly
Needs:       clear expected results; stable test data; one test per behavior
Cost:        writing and maintenance time; slow end-to-end suites
Verify:      a test **fails** before the fix and **passes** after (otherwise it proves nothing)
Related:     regression, acceptance criteria

*Choosing the level:* **unit** tests check a small piece quickly; **integration** tests check pieces working together; **end-to-end** tests click through the real app (slowest, most realistic). Favor many unit tests, some integration, few end-to-end.

### Logging and error visibility
Phrases:     "no idea what happened", "users say it failed"
What:        recording what the program did and what went wrong
Use when:    failures are intermittent or happen on other people's devices
Avoid when:  logging personal or secret data (passwords, tokens, card numbers)
Needs:       timestamps, context (which user action), severity, no sensitive data
Cost:        storage and noise; needs someone to look
Verify:      trigger a failure on purpose and find it in the logs
Related:     monitoring, reproduction case

### Acceptance criteria
Phrases:     "done when…", "how will I know it's right"
What:        specific, checkable statements of what "working" means
Use when:    any request beyond trivial; they are the bridge between the person's intent and verification
Avoid when:  they'd just restate the code
Needs:       observable results, not implementation
Cost:        a few minutes of thought
Verify:      each criterion can be checked by someone who didn't write the code
Related:     tests, requirement IDs

### Root cause vs. symptom fix
Phrases:     "just make the error go away"
What:        fix why it happened, not only what you see
Use when:    the symptom could recur or hide a wider issue
Avoid when:  an urgent mitigation is needed first (do both: stop the bleeding, then fix the cause)
Needs:       the reproduction case and a "why" you can state in a sentence
Cost:        more investigation
Verify:      the original reproduction no longer fails, and nearby cases still work
Related:     regression

## Questions a professional asks

- What exactly did you do, what did you expect, what happened instead?
- Does it happen every time, or only sometimes? What's different when it does?
- Which device, browser or version? Which account or data?
- When did it last work? What changed since (updates, new data, a deploy)?
- Is there an error message or a record of one? (Ask for a screenshot or the text.)
- What would "fixed" look like, and how would we check?

## Common misdiagnoses

- **Fixing the first suspicious thing** instead of reproducing the failure.
- **Blaming the last change** without evidence (version history helps).
- **Treating "slow" as a bug** when it's a design choice (`performance.md`).
- **Adding a retry to hide a real bug.** Retries cover transient faults, not logic errors.
- **Declaring victory without a test** that would catch it returning.

## How to verify

Mechanical: the reproduction no longer fails; the new test fails on the old code and passes on the new; existing tests still pass; a deliberate failure shows up in logs. Human: the person repeats their original steps on their own device.
