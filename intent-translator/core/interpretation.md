# Interpretation: Understand, Ground, Diagnose

Read this for phases 1 to 3. It covers recognizing intent, resolving ambiguous phrases, investigating, and finding hidden requirements without bloating the result.

## Contents
- Phase 1: Understand
- Ambiguous phrases
- Phase 2: Ground
- Phase 3: Diagnose
- The relevance test for hidden requirements
- Common misdiagnoses

## Phase 1: Understand

Extract four things in the person's world, not the engineer's:

- **Goal**: what they're trying to accomplish.
- **Felt problem or desired experience**: what bothers them or what they picture.
- **Audience and setting**: who uses it, on what device, in what situation.
- **Hard constraints** they actually stated: deadline, tools, budget, "must be like X".

Messy input is normal: dictated rambling, contradictions, emotion. Take the signal; never comment on the mess. When someone contradicts themselves, take the *last stated* preference, but flag a genuine contradiction instead of silently choosing.

## Ambiguous phrases

Words like "alive", "premium", "smooth", "weak", "professional", "clean" carry no single meaning. Handle them like this:

1. **List two to four plausible meanings.** For "feels alive" on a website: reactive controls (hover and press feedback), entrance or scroll motion, ambient background motion, richer visual hierarchy.
2. **Weigh each against evidence**: the project, the audience, adjacent statements, any reference they gave.
3. **If one clearly dominates, proceed and state it.** If two or more are plausible and lead to materially different builds, **ask, showing instead of describing**: "Is it closer to A: buttons and cards react when you touch them, B: sections fade in as you scroll, or C: the background gently moves?" People react to examples far better than they describe.
4. **Never include everything.** Covering every reading is a failure to understand, and it produces a bloated build the person didn't ask for.

## Phase 2: Ground

Skip this phase, silently, when there's nothing to inspect. Otherwise, in order:

1. **What exists?** Stack, framework, component library, design tokens, naming and style conventions, tests, existing loading and error patterns.
2. **Where does the complaint live?** Find the specific code, screen, clip or file. Don't diagnose "the button" in the abstract.
3. **What can be measured?** Timings, sizes, frame rates, response times, contrast ratios. A measurement turns "slow" into a fact.
4. **What do existing choices make cheap or expensive?**
5. **Write the spec in their idiom**: their stack, their conventions. If the real problem is structural, raise it as a separate decision.

For media (screenshots, recordings, audio) follow `core/multimodal.md` as part of this phase.

## Phase 3: Diagnose

**Name the real problem in one sentence before choosing a solution.** Test: could this sentence be wrong in a way that changes the build? If yes, confirm it with the person.

Typical diagnostic splits to try:

- slow in fact, or just silent while working (actual vs. perceived);
- too little feedback, or feedback in the wrong place;
- visually unpleasant, or structurally confusing;
- missing something, or doing the right thing badly;
- a taste preference, or a usability problem.

**Route to domains** via `references/INDEX.md`, at most three files. A request often spans domains ("my short feels boring" touches video editing, motion graphics and audio). Read each domain's *Questions a professional asks* and *Common misdiagnoses* sections where present.

## The relevance test for hidden requirements

A professional's value lies in what they raise *and* what they don't. A candidate requirement is included only if it passes **both**:

1. **Consequence**: if omitted, the stated goal fails, data or money is lost, someone is excluded or harmed, or a defect is likely and visible.
2. **Fit**: it applies to *this* request in *this* context, not to the category in general.

| Class | Meaning | Treatment |
|---|---|---|
| **Must** | The goal fails without it | In the spec |
| **Should** | Cheap now, expensive later, and professionals would expect it | In the spec, marked as added by me |
| **Could** | Nice, doesn't threaten the goal | One line under "Left out on purpose"; offered, not specified |
| **Skip** | Generic best practice with no consequence here | Not mentioned |

Budget: tier 1 at most two items; tier 2 about five; tier 3 organized by risk area rather than list length. A **"Left out on purpose"** line is required at tier 2 and above: it proves the omission was deliberate and gives the person a handle to pull a Could back in.

Never turn a small request into a pile of generic best practices.

## Common misdiagnoses

- **Treating a feeling as a speed problem.** "Feels slow" is often missing feedback, not slow work.
- **Solving the stated fix instead of the problem.** "Add a spinner" may be the wrong answer to "people think it's frozen".
- **Reading scale into vague size words.** "Thousands of users" rarely justifies distributed architecture.
- **Assuming a missing feature when a default is wrong.** Check whether the thing exists but is misconfigured.
- **Mistaking one example for the requirement.** The person's reference clip shows a *style*, not a spec; extract traits.
- **Over-translating.** If a plain sentence is enough, a term adds nothing.
