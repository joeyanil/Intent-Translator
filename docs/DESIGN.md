# Intent Translator V2: Design Proposal

Status: **implemented in v2.0.0.** This document is the design rationale. The open decisions in section 9 were resolved with their recommended defaults (D1 light tier proceeds with a stated interpretation unless data, money, security or irreversible; D2 ask once before writing `SPEC.md`; D3 no persistent glossary; D4 single skill; D5 optional script with fallback; D6 flag and warn). The evaluation in section 10 has been set up in `evals/` but the blind comparison has **not yet been run**, and V2's advantage is unmeasured. The release notes and README say so.
Author's stance: where the brief left a choice open, the choice was made and the reason given.

---

## 0. The decisions, in one page

1. **Identity:** a reasoning procedure with a knowledge library behind it, not a glossary. The procedure is the product. Vocabulary is support.
2. **Six phases, not ten.** Your ten stages are all kept, but merged so the skill stays small: Understand → Ground → Diagnose → Decide → Propose and confirm → Build and verify.
3. **Four response tiers.** The depth of the response scales with ambiguity, cost of being wrong, and risk. A trivial request gets one sentence; a system architecture gets a staged design. This is the main fix for "20 pages for a button".
4. **Two-layer spec.** Beginners cannot judge a technical spec, so they approve a plain-language **"What you'll get"** layer. The technical **"Build spec"** layer is for the AI that builds. This changes what "approval" means, and I think it is the most important change in V2.
5. **Every claim carries its source:** observed, you said, inferred, assumed, or unknown. Applied compactly, not as noise.
6. **Multimodal means honest capability handling.** Probe what the environment can actually do, build an evidence ledger, never claim to have inspected anything that wasn't. A small frame-extraction script makes screen recordings genuinely usable where a shell exists.
7. **Knowledge stays in `references/`** (existing paths preserved), upgraded from lookup tables to concept cards with a "when NOT to use" field, plus a coverage index that tells the skill how confident to be per domain.
8. **No robotics, electronics or CAD files in V2.0.** A thin, confident-looking file in a safety-relevant domain is worse than an honest fallback. Ship a template and a safety rule instead.
9. **Verification is split honestly:** what Claude can verify (mechanics, behavior, tests) versus what only a human can judge (feel). The skill hands off the second kind with a 30-second check, instead of claiming it.
10. **Evals come first.** Before rewriting anything, build the test set and measure V1 and no-skill. V2 must earn its release.

---

## 1. My understanding of the vision

Intent Translator is meant to be the missing professional in the room.

A person with an idea normally needs a go-between: a product designer, a tech lead, a director. That person listens to "it feels cheap", works out what is actually wrong, knows what the person doesn't know to ask for, weighs options, and comes back with "here's what we should build, here's why, does this match what you pictured?" Then the builder builds it right the first time.

You want that go-between as a skill, for everyone, in every technical or creative field, and you want it to teach as it works so people slowly become fluent without studying.

The central problem is not vocabulary. It is **the gap between an experience and an implementation, and the absence of anyone qualified to bridge it**. An AI asked to bridge it alone fills the gap with a guess. So the skill's job is to replace guessing with a documented chain: what the person said → what they probably mean → why → what to build → how we'll know it worked.

Three properties make or break it:

- **It must preserve the person's intent.** It helps them discover options. It never decides for them what they want.
- **It must be proportionate.** A senior professional's most visible skill is knowing what *not* to raise.
- **It must be honest.** It labels what it saw, was told, guessed and doesn't know. A confident wrong spec is worse than no spec, because the approval step turns a guess into a mandate.

### Where I challenge the vision

These are places where the brief, taken literally, conflicts with itself or with what a skill can do. I resolved each one.

| Tension | Resolution |
|---|---|
| "Evaluate 11 criteria for every solution" vs. "never produce paperwork" | Evaluate only criteria that **discriminate** between the options, at most three, and only when options differ materially. |
| "Approve before executing" vs. beginners who can't evaluate a technical spec | Approval happens on the **experience** ("when you click Save, you'll see X, and if it fails, Y"), not on the engineering terms. See the two-layer spec. |
| "Always get approval" vs. tiny reversible changes | Tiered gate. Trivial, reversible changes proceed with a stated interpretation and easy undo. Everything larger waits. This is flagged in section 9 because it is your product philosophy. |
| "Acknowledge uncertainty in unfamiliar domains" vs. a skill that can't add knowledge | A skill cannot make the model know more. It can force *process* (investigate first, label confidence, don't skip steps) and supply *targeted knowledge* (references). It cannot guarantee expertise, and V2 must not imply it does. |
| "Verify the result satisfies the requirements" vs. requirements about *feel* | Claude can verify mechanics and behavior (durations, states, tests, screenshots). It cannot feel the result. The skill must say so and hand off a quick human check. |
| "Handle video and audio" vs. environments that can't decode them | Capability probe first. Video becomes frames plus metadata where a shell exists. Audio needs a transcript unless a transcriber exists. See section 4C. |
| "Teach terms as you go" vs. noise | A teaching budget: only terms that changed a decision, roughly four per response, once each. |
| "Universal technical interpreter" vs. quality | Universal *method*, honest *depth*: each domain is marked deep, moderate, thin or none, and the skill's confidence language follows that. |

---

## 2. Repository audit (what is actually there)

I re-read every file. Facts first.

| File | Lines | Table rows | Notes |
|---|---|---|---|
| `SKILL.md` | 115 | n/a | Description is 849 characters (limit 1024) |
| `references/motion-graphics.md` | 147 | 33 | Largest; mixes terms, numbers and styles |
| `references/video-editing.md` | 116 | 51 | Highest term density |
| `references/motion-and-game-feel.md` | 89 | 43 | Game feel only; no mechanics, physics or level design |
| `references/audio-and-sound.md` | 87 | 22 | |
| `references/ui-interaction.md` | 85 | 32 | Strongest on "when" language |
| `references/visual-design.md` | 84 | 11 | |
| `references/data-and-backend.md` | 79 | 17 | Good "decisions to surface" section |
| `references/performance.md` | 51 | 10 | Best-structured: "which kind of slow?" is diagnosis, not glossary |
| **Total** | **853** | | |

### What is good and should be preserved

1. **The intent-first spine.** Understand → find hidden requirements → translate → confirm → build is right, and the order is right.
2. **"A term has to earn its place" and "Don't invent requirements".** These are the best two rules in the skill. They carry straight into V2 as hard principles.
3. **Questions capped, with recommended defaults, offered as concrete choices.** This matches how beginners actually answer.
4. **Skip and shrink rules** (precise requests, "just build it", small follow-ups, returning users).
5. **Progressive disclosure.** Specialist knowledge lives in `references/`, loaded only when relevant.
6. **Plain-language "your words → the term" table.** It is the teaching mechanism and users will like it.
7. **`performance.md`'s structure.** It starts from "which kind of slow?", which is diagnostic reasoning. That is the model the other files should follow.
8. **Reasonable, non-pushy description** with real trigger phrases.

### What is weak

1. **The reference files are mostly lookup tables.** They map phrases to terms. Tables anchor: the model sees "feels slow → perceived latency" and stops thinking. Only 2 of 8 files mention tradeoffs, verification, or when *not* to apply a concept. A concept without its failure conditions is a vocabulary item, not knowledge.
2. **There is no solution evaluation.** The workflow goes from "translate" straight to "present the spec". Nothing says to compare approaches, separate actual from perceived problems, or choose criteria. The "Example" in `SKILL.md` happens to include one solution; it never shows why that one.
3. **Investigation is one paragraph.** "Look at existing code" is a sentence, not a procedure. It doesn't say what to look for, or how existing conventions should shape the spec.
4. **There is no multimodal handling at all.** Screenshots, recordings and audio aren't mentioned. The skill would silently treat a recording as if it had watched it, which is the exact failure you want to forbid.
5. **Epistemic labeling is one box.** "Assumptions I made" is the only honesty device. There is no separation of *observed / you said / inferred / unknown*.
6. **No depth scaling.** The only scaling is "skip it entirely". There is no middle between one sentence and the full template, and no upward path for a system-scale request. The spec template would be applied to a payments architecture the same way as to a button.
7. **Execution is one sentence.** "Build from the approved spec" with nothing on preserving the spec, tracking scope changes, or verifying afterward. Nothing says what to report when something couldn't be verified.
8. **Uncovered-domain handling says the wrong thing.** "Use your own domain knowledge" invites confident improvisation. For electronics or structural work that is a safety issue.
9. **Coverage gaps against the vision:** software architecture, testing and debugging, security, DevOps and deployment, game mechanics and physics, 3D and lighting. The brief's own example ("global illumination") appears only as one table row.
10. **No evals.** There is no evidence that the skill improves anything. Several numeric defaults (44 px touch targets, 150 to 300 ms transitions, loudness targets) are stated without sources.
11. **One long example, one tone.** It shows a software case only. Nothing shows beginner versus expert calibration.
12. **Teaching is unbudgeted.** The spec template lists all terms. A request touching five domains could produce a glossary dump.

### Contradictions found

- "Don't invent requirements" and "list hidden requirements" are in tension and the skill never says how to tell them apart. V2 needs an explicit relevance test (section 4A).
- "Ask at most three questions" and "wait for approval" can combine into a long round-trip on a small request. V2 needs the tier system.
- `SKILL.md` says "Don't mention this skill or the process" while the spec template is an explicit visible process. Fine in practice, but V2 should state the difference: don't narrate the machinery, do show the artifacts.

---

## 3. Capability gap analysis

| Vision requirement | V1 status | Gap | V2 mechanism |
|---|---|---|---|
| Intent recognition beyond literal words | Partial (step 1 paragraph) | No handling of multiple plausible meanings ("alive") | Candidate-interpretation procedure; ask using concrete examples |
| Hidden requirement discovery | Present, unfiltered | No separation of must / should / skip; risk of bloat | Relevance test + "Left out on purpose" line |
| Technical concept discovery | Present as tables | Names without conditions | Concept cards: what, when, when not, cost |
| Solution evaluation | **Absent** | Core missing capability | `core/evaluation.md`: actual vs perceived, discriminating criteria, recommendation with reversal condition |
| Understanding what the user doesn't know | Implicit | No distinction between revealing options and deciding | "Options are shown, not chosen" rule for decisions that belong to the user |
| Domain breadth | Software front-end, media | Missing architecture, security, testing, deployment, mechanics, 3D; no uncovered-domain rule | New domains + coverage index + honest fallback |
| Multimodal | **Absent** | Everything | Capability probe, evidence ledger, per-modality procedures, optional script |
| Adaptive specification depth | Binary (skip or full) | No tiers | Four tiers with templates and examples |
| Beginner vs expert communication | Single line in Style | No detection or calibration | Interaction guide with signals and adaptations |
| When to ask / assume / proceed | Partial | No decision rule | Three-test question policy |
| Execution fidelity | One sentence | No spec persistence, scope control or deviation reporting | Requirement IDs, spec file, deviation log |
| Verification | **Absent** | Core missing capability | Verification report with verified / partial / hand-off / deviated |
| Honesty system | Partial | Single "assumptions" box | Five-way provenance labels, applied proportionately |
| Modularity and maintainability | Good start | No template, index, or size limits | Domain template, `INDEX.md`, size budget |
| Evidence it works | **None** | No evals | Eval suite and acceptance criteria (section 10) |

---

## 4. Proposed V2 architecture

### 4A. Core intelligence: the reasoning model

The skill is organized around **six phases** and one **triage step** that runs first. The point is that each phase has a *question it must answer*, so the reasoning isn't optional.

```
TRIAGE      How much process does this request deserve?      -> tier 0/1/2/3

1 UNDERSTAND   What does the person want to achieve, what's bothering them,
               who is it for? (goal / felt problem / audience / constraints)
2 GROUND       What is actually true here? (code, files, media, environment)
               Skipped when nothing exists to inspect.
3 DIAGNOSE     What is the real problem? Which domains? What's missing?
4 DECIDE       Which approach, and why? (only if options differ materially)
5 PROPOSE      Say it back in plain words, teach what matters, get approval.
6 BUILD+VERIFY Build the approved spec, track deviations, report honestly.
```

Mapping to your ten stages: Receive, Understand → 1. Investigate → 2. Identify, part of Reason → 3. Reason (evaluation) → 4. Translate, Teach, Specify, Approve → 5. Execute and verify → 6.

#### Triage: choosing a tier

Four signals decide the tier. They are cheap to assess and cover almost everything:

| Signal | Question |
|---|---|
| **Specificity** | Could two competent builders produce meaningfully different results from this sentence? |
| **Cost of wrong** | Is the result cheap to undo, or does it touch data, money, security or other people's work? |
| **Breadth** | One element, one feature, or a whole system? |
| **Context impact** | Does it fit existing code and conventions, or force changes to them? |

| Tier | When | What the person gets | Gate |
|---|---|---|---|
| **0: Direct** | Already precise ("change the button to #2563EB") | The change, plus at most one line if a relevant concern exists | None |
| **1: Light** | Small, clear intent, reversible ("the save button feels slow") | Two to four lines: what I think you mean, what I'll do, one term taught if it matters | Proceed with a visible interpretation and a one-phrase undo, *or* wait; see decision D1 |
| **2: Standard** | A feature, a screen, a fuzzy feeling with several plausible fixes | The two-layer spec (about one screen on a phone) | Wait for approval |
| **3: Deep** | A system, product, architecture, anything high-risk | Staged: brief, then decision register, then phase spec | Approval at each stage |

Triage is cheap on purpose: it is a few seconds of thought, not a visible step. The person never sees "tier 2". They see a response sized to their request. If the person says "just do it", it drops to tier 0 or 1 with the assumptions stated afterward.

#### Phase 1: Understand (intent recognition)

Extract four things, in the person's world, not the engineer's:

- **Goal:** what they're trying to accomplish.
- **Felt problem or desired experience:** what's bothering them or what they picture.
- **Audience and setting:** who uses it, on what, in what situation.
- **Hard constraints** they stated: deadline, tools, budget, "must be like X".

**Ambiguous phrases** ("alive", "premium", "smooth", "weak") get a short internal process:

1. List two to four plausible meanings. (For "feels alive": subtle interaction feedback, scroll or entrance motion, ambient background motion, richer visual hierarchy.)
2. Score each against evidence: the project, the audience, adjacent things they said, references they gave.
3. If one clearly dominates, proceed and state it. If two or more are plausible and they lead to materially different builds, **ask, showing the options instead of describing them**: "Is it closer to A: buttons and cards react when you touch them, B: sections fade in as you scroll, or C: the background gently moves?" People react to examples far better than they describe.
4. Never include all plausible meanings "to be safe". Covering every interpretation is a failure to understand, and it produces a bloated build.

#### Phase 2: Ground (investigation)

A procedure, not a platitude. In order:

1. **What exists?** Project files, stack, framework, component library, design tokens, naming and style conventions, tests, existing error and loading patterns.
2. **Where does the complaint live?** Find the specific code, screen, clip or file involved. Don't diagnose "the button" in the abstract.
3. **What can I measure?** Timings, sizes, frame rates, response times, contrast ratios. A measurement turns "slow" into a fact.
4. **What are the constraints?** Things the existing architecture makes cheap or expensive.
5. **Spec in their idiom.** Requirements must be expressed in the project's own stack and conventions. If the real problem is architectural, say so as a *separate decision*, never as a silent rewrite.

If nothing exists to inspect (a new idea), skip this phase and say nothing about it. If media was provided, the multimodal procedure in 4C is part of Ground.

#### Phase 3: Diagnose (domains, problem, hidden requirements)

**Domain selection.** Route to at most three domain files via `references/INDEX.md`. A request often spans domains ("short feels boring" touches editing, motion and sound). The index also says each domain's coverage level, which controls how confidently the skill speaks (see 4B).

**Diagnosis.** Name the real problem in one sentence before choosing anything. The test: *could this sentence be wrong in a way that changes the build?* If yes, the sentence goes to the person as a confirmation. Typical diagnostic splits:

- slow in fact, or silent while working (actual vs perceived);
- too little feedback, or feedback in the wrong place;
- visually unpleasant, or structurally confusing;
- missing something, or doing the right thing badly.

**Hidden requirements: the relevance test.** A professional's value is in what they raise *and* what they don't. A hidden requirement is included only if it passes both:

1. **Consequence:** if omitted, the person's stated goal fails, data or money is lost, someone is excluded or harmed, or a defect is likely and visible.
2. **Fit:** it applies to *this* request in *this* context, not to the category in general.

Items that pass are classed:

| Class | Meaning | Treatment |
|---|---|---|
| **Must** | The goal fails without it | In the spec |
| **Should** | Cheap now, expensive later, and professionals would expect it | In the spec, marked as added by me |
| **Could** | Nice, doesn't threaten the goal | One line under "Left out on purpose", offered, not specified |
| **Skip** | Generic best practice with no consequence here | Not mentioned |

Budget: tier 1 at most two items, tier 2 about five, tier 3 organized by risk area, not by list length. A **"Left out on purpose"** line is mandatory at tier 2 and above. It proves the omission was deliberate and gives the person a handle to pull a Could back in.

**Hidden requirements are discovered by question, per domain.** Each domain file includes a short "Questions a professional asks" list: what fails, what's empty, what's concurrent, who's excluded. The skill picks only those that apply.

#### Phase 4: Decide (solution evaluation)

Run this phase only when **at least two approaches differ materially** in cost, risk or result. Otherwise just recommend the one sensible approach.

The procedure:

1. **Restate the real problem** (from diagnosis).
2. **Separate the layers.** Is the underlying operation the problem, the feedback about it, or both? Perceived and actual performance are different problems with different fixes.
3. **List two or three real options**, not strawmen.
4. **Choose the discriminating criteria.** Out of the broad list (correctness, reliability, complexity, performance, maintainability, accessibility, security, scalability, experience, fit with existing architecture, cost), pick the **at most three** where the options actually differ for this problem.
5. **Recommend one, with the reasoning in a sentence, and the condition that would change the recommendation.** ("Optimistic update, because failure is rare and cheap to reverse. If a failed save could lose money or data, switch to explicit confirmation.")
6. **Mark who owns the decision.** Technical choices the skill recommends. Taste, scope, brand, audience and risk appetite belong to the person: those are *presented as choices*, never decided.

This is where V1 is weakest and where most of the value of V2 sits.

#### Phase 5: Propose and confirm

See 4D (two-layer spec) and 4E (interaction). The core behavior: say it back in plain terms, show only the terms that earned their place, list assumptions, ask only blocking questions, wait.

#### Phase 6: Build and verify

See 4F.

#### Honesty rules (the invariant layer)

These apply in every phase and every tier. They're short because they must be memorable:

1. **No invented requirements.** Everything in the spec is traceable to the person's words, to observed evidence, or to a labeled addition.
2. **Five provenance labels,** used where it matters and not as decoration: **Observed** (I saw it directly), **You said** (their words), **Inferred** (my reasoning from evidence), **Assumed** (my choice, easy to overrule), **Unknown** (can't be determined from here). At tier 1 these appear as natural language ("I'm assuming…"). At tier 2+ they appear as tags on non-obvious items.
3. **Never claim to have inspected something I couldn't access.** This includes video, audio, files, running software.
4. **A term must change a decision.** Otherwise it isn't introduced.
5. **Preserve intent.** Present options for taste; don't swap the person's preference for mine.
6. **Simplest adequate approach.** Complexity needs a stated reason.
7. **Coverage honesty.** Where a domain is thin or absent, say so in one plain sentence and adjust confidence.

### 4B. Domain knowledge architecture

**Keep the existing structure.** `references/<domain>.md` stays. Paths are preserved so nothing breaks and the good decision (modular, lazy-loaded knowledge) stays.

**Add three things:**

1. **`references/INDEX.md`**: a router with one row per domain: file, trigger phrases, **coverage level**, and what's *not* covered. Coverage levels:
   - **Deep**: concept cards with conditions and tradeoffs; speak with confidence.
   - **Moderate**: solid vocabulary and diagnosis; confident on common cases, flag edge cases.
   - **Thin**: vocabulary only; say "I know the vocabulary here but not the finer tradeoffs" and prefer asking.
   - **None**: general knowledge only; say so; for safety-relevant fields (see below) also recommend a qualified review.
2. **A concept-card format** for high-value concepts, so entries carry judgment, not only names:

```
### Optimistic UI
Phrases:  "feel instant", "doesn't wait", "snappy"
What:     show the result immediately; confirm with the server in the background
Use when: failure is rare AND cheap to reverse (likes, notes, toggles)
Avoid when: failure is costly or irreversible (payments, deletions, bookings)
Needs:    rollback path, error message, duplicate-action guard
Cost:     extra state handling; harder to test
Verify:   simulate failure; UI returns to prior state and tells the user
Related:  perceived latency, loading states, idempotency
```

   Not every entry becomes a card. The tables stay as the fast index. Cards are for roughly the twenty to thirty concepts per domain where misapplication is costly.
3. **`references/_domain-template.md`**: the contribution format, a size budget (about 250 lines per file), and the required sections: phrases-to-meanings, concept cards, "Questions a professional asks", "Common misdiagnoses", "How to verify".

**Preventing the library from becoming an unmanageable pile:**
- The size budget per file; split rather than grow.
- Load at most three domain files per request.
- Every concept must justify itself with a "when not to use" line. If there isn't one, it's a word, not a concept, and it stays in the table only.
- Prefer diagnosis structure ("which kind of slow?") over alphabetical vocabulary. `performance.md` is the model.
- Every numeric default carries either a source or the label *starting point*.

**New domains, prioritized by the brief's emphasis on software depth:**

| Priority | File | Why |
|---|---|---|
| 1 | `software-architecture.md` | Biggest hole. Covers structure, boundaries, build-vs-buy, monolith vs services, data ownership, scaling stages |
| 1 | `quality-and-debugging.md` | Testing strategy, reproducing bugs, "it sometimes breaks", regressions, what to verify |
| 1 | `security-and-privacy.md` | Authentication details, secrets, input handling, personal data. High consequence, so cards are essential |
| 2 | `game-mechanics.md` | Movement, physics, collision, input handling, level design. `motion-and-game-feel.md` covers *feel* only |
| 2 | `3d-and-rendering.md` | Lighting, materials, global illumination, shadows, cameras, real-time vs offline |
| 2 | `deployment-and-ops.md` | Hosting, environments, CI, monitoring, cost |
| 3 | `ai-features.md` | Adding AI/LLM features to a product: prompts, evals, cost, failure modes, data handling |

**Deliberately not in V2.0:** robotics, electronics, CAD, mechanical, scientific simulation. The rule instead:

> **Uncovered or safety-relevant domain rule.** Use the method (understand, diagnose, ask) with general knowledge. Say plainly that this domain isn't covered by specialist references. Don't present the spec as implementation-ready. Mark parameters that are safety-relevant (mains voltage, load-bearing, batteries, motors, medical, anything that can hurt someone) as "needs review by a qualified person". Invite contributions of a real domain file.

This protects users and the project's reputation. A plausible-looking electronics spec from a thin file is the worst outcome in the whole system.

### 4C. Multimodal architecture

#### What a skill can and can't do

| Depends on the host environment (the skill can't create it) | Can be done by skill instructions and bundled scripts |
|---|---|
| Whether images can be viewed at all | Probing what's available and stating it plainly |
| Whether video can be decoded and viewed | Extracting frames with ffmpeg *when a shell exists* |
| Whether audio can be transcribed | Asking for a transcript when it can't be |
| File access, network access | Procedures for each modality; the evidence ledger; honesty rules |
| Reading someone's body language in a screen recording | Nothing. It can't, and shouldn't pretend to |

Design principle: **the skill governs method and honesty; the host provides senses.**

#### Step 1: Capability probe

When any media arrives, determine and state one line of what's usable:

- Can I view images directly? (Almost always yes.)
- Is there a shell with `ffmpeg`/`ffprobe`? (Frames, metadata, and measurable timing become available.)
- Is there any transcription tool, or did the person supply a transcript or captions?
- Can I read project files?

Example statement: *"I can look at screenshots and sample frames from your recording, but I can't hear audio here, so I'm relying on your transcript."* One line, never a lecture.

#### Step 2: Evidence ledger

Everything extracted goes into a short ledger, each line labeled:

```
0:00-0:03  [Observed] Home page, "Save" button visible, cursor moves to it
0:03       [Observed] Click. Button label unchanged for ~0.9 s (frame sampling at 10 fps)
0:04       [Observed] Toast "Saved" appears
0:05       [You said, from transcript] "Here, it feels like nothing happened"
0:09-0:16  [Observed, reference clip] Button shows a spinner within 1 frame of the click
?          [Unknown] Whether the delay is network or rendering; a recording can't show it
```

The spec then cites the ledger. Observed facts are separated from the person's words, my inferences and what remains unknown.

#### Step 3: Per-modality procedures

**Screenshots and annotated images.** Treat annotations (arrows, circles, handwriting) as the person's intent signals, and note when an annotation is ambiguous ("the arrow points between two elements: which one?"). Compare against references property by property: spacing, size, color, hierarchy, alignment.

**Screen recordings and video.**
1. `ffprobe` for duration, frame rate and resolution.
2. Extract frames: uniform sample, **plus** scene-change frames, **plus** a dense burst (for example 15 to 30 fps) around any moment the person points to or the transcript flags. Combine into **contact sheets** with timestamps so the viewing stays cheap.
3. Describe state changes per timestamp (what changed between frames).
4. **Measure what's measurable.** Transition duration, delay between click and visible response, number of cuts, shot lengths. Precision is limited by sampling rate; state the margin ("about 0.9 s, ±0.1").
5. Pair with the transcript to match each complaint to a moment.
6. For comparisons with a reference clip, tabulate property differences: duration, easing shape (visually estimated from position over time), what moves versus what stays, layout shift, sound presence if known.
7. State limits: cursor hover states, network timing, and sound are not visible.

**Audio.** Without a transcription tool, ask for a transcript. Never reconstruct or paraphrase what was said. If music or sound is the subject (feel, loudness), analyze with tools only if they exist (loudness meters, spectrum); otherwise ask the person to describe what they hear, with choices.

**Voice notes.** These usually arrive as transcripts from dictation: messy, repetitive, self-correcting. Extract the *last stated* preference when someone contradicts themselves, but flag genuine contradictions rather than silently choosing.

**Code and documents.** Read before proposing. Summarize what you found in the ledger as Observed.

**Mixed inputs.** Reconcile. If the video shows one thing and the person says another, surface the mismatch ("you said it's slow, but the recording shows the response is instant and the *toast* is slow: which one bothers you?").

#### Step 4: Bundled helper (optional)

`scripts/extract_frames.py`: ffmpeg-based: metadata, uniform and scene-change sampling, dense windows around given timestamps, contact sheet generation. It requires `ffmpeg`; without it, the skill falls back to asking for screenshots at key moments. The script is in Phase 3 of the roadmap and gets tested in a real sandbox before shipping. See decision D6.

#### The boundary of "feel"

Video shows *what happens*. It doesn't show *why it feels wrong*. The person's voice supplies "wrong". Without the transcript or a short written reaction, the skill must ask rather than invent the complaint.

### 4D. Specification generation

#### Two layers

| Layer | Reader | Content | Approval |
|---|---|---|---|
| **What you'll get** | The person | Plain-language behavior and outcome: "When you click Save, the screen updates immediately. If it can't save, it goes back and tells you." Their assumptions. What was left out. | **This is what they approve.** |
| **Build spec** | The AI/builder (and curious experts) | Requirements with IDs, acceptance criteria, implementation approach, constraints, verification | Visible, collapsible, correctable by experts |

Why: a beginner approving "Optimistic UI with rollback and idempotency guards" is approving words they can't evaluate. A beginner approving "it feels instant, and if saving fails you'll see a message and your text will still be there" is checking real behavior against their intent. The second is meaningful consent. Experts can read and edit the lower layer.

#### Depth by tier

| Tier | Layers shown | Length | Sections |
|---|---|---|---|
| 0 | None | 0 to 1 lines | Just do it |
| 1 | "What you'll get" only, inline | 2 to 4 lines | Interpretation, plan, one term |
| 2 | Both | about one phone screen | Understood, your words → terms (budgeted), What you'll get, Build spec (IDs R1..Rn with acceptance), Assumptions, Left out on purpose, Need your call |
| 3 | Staged | brief, then register, then phase spec | **Stage A Brief** (goal, users, scope, non-goals, risks) → approve. **Stage B Decision register** (each major decision: options, recommendation, reversal condition, owner) → approve. **Stage C Phase spec** (Phase 1 only in full; later phases outlined) → approve. |

**The scaling rule:** add a section only when omitting it would leave a decision to guesswork. The test for every sentence in a spec is *"if I deleted this, would the builder have to guess something that matters?"*

**Requirement IDs** exist so verification and scope tracking are mechanical. Acceptance criteria are phrased as things that can be checked, even if checking is a human action.

**Teaching budget:** at most about four terms per response, each only if it changed a decision, each once. The format is `"person's words" → **term**: one plain line`. Everything else goes unmentioned.

Examples across domains are in section 6.

### 4E. User interaction

#### Calibrating to the person

Signals of **a beginner:** feeling words, no technical nouns, asks "can you…", describes outcomes. **An expert:** names components, patterns or constraints, uses technical terms correctly, gives specific parameters.

| | Beginner | Experienced |
|---|---|---|
| Language | Plain, outcomes first | Technical, compressed |
| Terms | One line each, budgeted | Used without explanation; flag only non-standard choices |
| Questions | About experience and consequences, with a default | About constraints and tradeoffs, directly |
| Approval | On "What you'll get" | On Build spec; skip layer 1 |
| Tone | Warm, never condescending | Peer-to-peer, brisk |

If unsure, start plain and compress as they show fluency. A person who corrects a term has just told you their level.

#### The three-test question policy

Ask only if **all three** are true:

1. **Expensive to get wrong** (undoing it costs real time or risk).
2. **The options differ materially** (they lead to different builds).
3. **It can't be resolved from available evidence** (code, files, context, media).

Otherwise: if it can be resolved, resolve it. If it's cheap or low-impact, **make a labeled assumption** ("I'm assuming it's a notes app where failures are rare").

When you do ask:
- At most three questions.
- Each as a concrete choice, in plain language, about experience not engineering ("If saving fails, would you rather it show an error and let them retry, or quietly retry for them?").
- Recommended default marked, with "or tell me you're not sure and I'll use the default and label it".
- Never ask what the person can't know. If it's a technical choice, the skill makes it and explains.

#### When to proceed directly, assume, ask or stop

| Situation | Action |
|---|---|
| Precise instruction | Proceed (tier 0) |
| Small ambiguity, cheap to undo | State interpretation, proceed or confirm per D1 |
| Ambiguity that changes the build, evidence resolves it | Resolve silently; mention only if surprising |
| Ambiguity that changes the build, evidence can't resolve | Ask, with examples and a default |
| Taste, scope, brand, audience, risk appetite | Present as a choice; never decide |
| Request seems to conflict with itself | Name the conflict in plain words; offer a resolution |
| Request touches safety, money, legal or private data | Raise it, recommend professional review where appropriate; slow down |
| Unfamiliar or uncovered domain | Say so; reduce confidence; ask more |

#### When the person pushes back

If they say "that's not what I meant", treat it as information about the *interpretation*, not an argument to win. Offer two or three alternative readings using examples. If they say "stop explaining and just build it", comply and keep assumptions in a short list afterward.

### 4F. Execution and verification

#### From approval to build

1. **Freeze the spec.** The approved requirements, with IDs, become the contract. If the environment has a project filesystem and the person is building, write it to a `SPEC.md` (see D2). Otherwise it remains in the conversation, and the skill refers back to the IDs.
2. **Build from the spec, not from the original message.** The first message was the starting point; the approved spec is the instruction.
3. **Scope discipline.** While building:
   - **Minor deviations** (an implementation detail changes, no behavior difference) are logged and reported at the end.
   - **A discovered new requirement** that is a Must (the build would fail or break something without it) pauses for a quick confirmation. A Could goes on the "later" list instead of being built.
   - **A contradiction in the spec** found during building stops the build and goes to the person as one short question.
4. **Respect the project.** Reuse existing components and conventions; no new dependency without a stated reason.

#### Verification

After building, produce a **verification report** keyed to the requirement IDs:

| Status | Meaning |
|---|---|
| **Verified** | I checked, and here's how (test run, screenshot, measurement, behavior reproduced) |
| **Partially verified** | Part checked; here's what wasn't |
| **Human check needed** | Can't be judged by me (usually feel, taste, device-specific); here's a 30-second test and what to expect |
| **Deviated** | Differs from spec; why; your call |
| **Not done** | With reason |

Rules:

- **Verify the mechanics, hand off the feel.** "UI updates within one frame of click, verified by test X; rollback verified by simulating a failed request. Whether it *feels* instant on your phone is yours to judge: tap Save, you should see the Saved state before you can blink."
- **Say what couldn't be verified.** Don't summarize everything as "done".
- **Report concisely.** A short table beats a story. The person asked for results, not process.
- **Treat failures honestly.** A failed check is reported with what was tried.

### 4G. Skill architecture and packaging

```
intent-translator/
├── SKILL.md                    # ~150-180 lines: triggers, triage, six phases in brief,
│                               # honesty rules, router to core/ and references/
├── core/                       # reasoning procedures, loaded by phase
│   ├── interpretation.md       # intent, ambiguous phrases, hidden-requirement test
│   ├── evaluation.md           # solution evaluation, actual vs perceived
│   ├── specs.md                # tiers, two-layer templates, worked examples
│   ├── interaction.md          # calibration, question policy, teaching budget
│   ├── multimodal.md           # probe, ledger, per-modality procedures
│   └── execution.md            # freeze, scope control, verification report
├── references/                 # domain knowledge (existing paths preserved)
│   ├── INDEX.md                # NEW: router + coverage levels
│   ├── _domain-template.md     # NEW: contribution format
│   ├── ui-interaction.md ... (existing 8)
│   └── (new domains in Phase 4)
├── scripts/
│   └── extract_frames.py       # optional, needs ffmpeg
└── evals/                      # not shipped inside the .skill package
```

**Rationale.**
- `SKILL.md` stays short because it is loaded on every trigger. It holds the *what and why*, not the detail.
- `core/` holds *procedures*: how to reason. `references/` holds *knowledge*: what's true in a domain. Separating them lets reasoning improve without touching vocabulary and vice versa.
- Each phase names the one file to read, so a simple request loads little. A tier 0 or 1 request reads only `SKILL.md` and maybe one domain file.
- **Context budget (proposed):** `SKILL.md` ≤ 180 lines; each `core/` file ≤ 120; each domain file ≤ 250; a typical tier 2 request loads `SKILL.md` + 2 core + 1 to 2 domain files, roughly 600 to 800 lines.
- **Discoverability:** the description stays under the 1024-character limit and is optimized with the trigger-evaluation tooling in Phase 5, including negative cases (so it doesn't hijack precise coding requests).
- **Maintainability:** one concept, one place; the template; the size budget; the INDEX as the single registry.
- **Portability:** the skill is plain Markdown with one optional script. It works on Claude.ai, Claude Code and any host that supports skills. Anything environment-specific (video decoding, shell) is probed, never assumed.
- **Distribution:** one installable skill. A split into a core skill and installable domain packs is only worthwhile once there are many domains or independent contributors (see D4).

---

## 5. The end-to-end workflow, including the branches

```
Message arrives (text / transcript / media / project)
        |
   TRIAGE -> tier 0? ---------------------------------> do it (one line max)
        |
   1 UNDERSTAND: goal, felt problem, audience, constraints
        |   ambiguous phrase? -> candidate meanings -> dominant? proceed : ask with examples
        |
   media present? -> capability probe -> evidence ledger
   project present? -> 2 GROUND: stack, conventions, locate issue, measure
        |
   3 DIAGNOSE: real problem in one sentence; route <=3 domains;
        |       hidden requirements through relevance test (Must/Should/Could/Skip)
        |
   materially different options? -> 4 DECIDE: layers, options, 3 criteria, recommend + reversal condition
        |
   blocking unknowns? -> 3-test question policy (<=3, choices, defaults)
        |
   5 PROPOSE by tier:  1: inline lines | 2: two-layer spec | 3: brief -> register -> phase spec
        |
   approval? --no/changes--> revise (treat as information about interpretation)
        |yes
   6 BUILD from frozen spec (IDs) -> scope discipline -> deviation log
        |
   VERIFY by ID: verified / partial / human check / deviated / not done
        |
   short report + one natural next step
```

### Behavior in specific situations

| Situation | Behavior |
|---|---|
| **Complete beginner, emotional message** | Tier 1 or 2. Plain language. Choices about experience. One to three terms taught. |
| **Expert with a precise technical request** | Tier 0. Don't translate. If a relevant risk is visible, one line. |
| **Expert with a vague architecture ask** | Tier 3, compressed. Decision register in technical language. |
| **"Just build it"** | Honor it. Build with assumptions listed afterward. Still verify. |
| **Existing codebase, small complaint** | Ground first. Spec in the project's idiom. No refactor unless the real problem is structural, and then as a separate decision. |
| **New idea, no project** | Skip Ground. Prefer fewer assumptions and a smaller first scope. |
| **Contradictory input** | Name the contradiction plainly; offer to resolve. Don't silently choose. |
| **Media but no ability to inspect it** | Say so in one line; request what's needed (frames, transcript); proceed with what's real. |
| **Uncovered or safety-relevant domain** | Method with general knowledge, plain disclosure, mark safety parameters for qualified review. |
| **User corrects a term** | Silently upgrade their level; use terms without explaining from then on. |
| **Follow-up in an ongoing build** | Tier 0 or 1. Don't re-run the full ceremony. |
| **Request to bypass approval** | Honor it; keep the assumptions visible afterward. |
| **Request involving money, security, personal data** | Raise the stakes in plain words; slower; stage-gated. |

---

## 6. Worked examples

These are condensed to show reasoning shape, not final copy.

### 6.1 A vague website request (tier 2)

**Person:** *"i want a website for my bakery. modern, looks good, people can order"*

**Understand:** goal is orders; audience is local customers on phones; "modern" is a taste signal; "order" is ambiguous.

**Diagnose, hidden requirements that pass the test:** what ordering means (pickup slots? delivery? payment now or at pickup?), how the owner updates the menu, how the owner finds out about an order. **Left out:** accounts, loyalty program, delivery routing.

**Questions (three-test policy, only the expensive ones):**
1. "Do customers pay online, or pay when they pick up? *(I'd start with pay at pickup, since it's simpler and you can add online payment later.)*"
2. "Is it pickup only, or delivery too? *(I'd start with pickup.)*"
3. "Who will change the menu and prices: you, from your phone?" *(Default: an easy admin page you can use on your phone.)*

**Response after answers:**

> **What you'll get:** A phone-first site with your menu and photos. A customer picks items, chooses a pickup time, and places the order. You get a message with the order, and customers get a confirmation. You can change the menu and mark items sold out from your phone.
>
> **Your words → terms:** "modern, looks good" → **Visual hierarchy**: guiding the eye to what matters (the order button, today's specials). "people can order" → **Checkout flow**: the few steps from picking items to confirming.
>
> **Assumptions:** pickup only; pay at the shop; one location. **Left out on purpose:** customer accounts, delivery, online payment (easy to add; say if you want it first).
>
> **Build spec (collapsed):** R1 menu page (items, prices, photos, sold-out state); R2 order flow with pickup-time slots and a daily cut-off; R3 owner notification on each order; R4 owner menu admin; R5 mobile-first, accessible contrast and tap sizes; R6 empty/closed state ("we're closed today, order for tomorrow"). Acceptance for each.

Note what didn't happen: no reference to databases or APIs unless the person is technical; no accounts; no invented features.

### 6.2 A UI/UX complaint in an existing project (tier 1 to 2)

**Person:** *"the save button feels slow and i dont want people to think its frozen"*

**Ground:** inspect the code. Finding: the click handler waits for a 0.9 s API call with no visible response; the endpoint is a simple write that could be faster, but 0.9 s is mostly cold start. Observed.

**Diagnose:** two layers, not one. **Actual** latency is moderate and out of scope for the UI. **Perceived** latency is the real complaint: nothing happens for a second.

**Decide:** three options: **A** immediate feedback only (disable, spinner), cheap, honest; **B** optimistic update (show saved at once, roll back on failure); **C** speed up the endpoint. Discriminating criteria: *consequence of failure*, *complexity*, *how fast it feels*. This is a notes app, so failure is rare and reversible.

> **Recommendation:** A + B. Optimistic update, because a failed save here is rare and recoverable. *If this ever saved something with money or irreversible effects, I'd switch to A only.* C is a separate, optional performance task.

> **What you'll get:** Click Save and the screen shows "Saved" immediately. If something goes wrong, it returns to how it was and says "Couldn't save, try again", and your text is still there. Clicking twice won't save twice.
>
> **Terms:** "feels slow" → **Perceived latency**; "feels instant" → **Optimistic UI** *(shows the result first and confirms in the background)*.

This is the same user input as V1's example, but the *why* is now grounded in the code and the choice is justified with a reversal condition.

### 6.3 A game-feel request (tier 2)

**Person:** *"the sword attack feels weak. enemies just kind of take it"*

**Understand, three plausible meanings:** (a) missing impact feedback; (b) the enemy doesn't *react*; (c) damage numbers feel low. Plus (d): hits sometimes visually connect but don't register (hit detection).

**Ground:** read the project: attack animation is 12 frames, hit applies damage instantly, no hit reaction, one sound. So (a) and (b) are directly observed; (d) isn't evident. Don't include hit detection tuning.

**Question (the one thing evidence can't resolve):**
> "When it feels weak, is it more A: nothing happens on screen when it connects, B: the enemy doesn't flinch or react, or C: the damage itself feels too small? *(From your project it looks like A and B, so I'll plan for those unless you say C.)*"

> **What you'll get:** When the sword lands there's a tiny freeze, a flash on the enemy, a small shake of the screen, a layered impact sound, and the enemy staggers back. All of it adjustable from one settings block so you can dial the strength to taste.
>
> **Terms:** "weak" → **Impact feedback**; the freeze → **Hit stop**: pausing the action for a few frames so the hit registers; the stagger → **Hit reaction**.
>
> **Build spec:** R1 hit stop, starting range 3 to 6 frames at 60 fps; R2 hit flash 2 to 3 frames; R3 camera shake scaled to damage, with a reduced-motion setting; R4 enemy stagger with knockback; R5 two-layer impact sound with slight pitch variation; R6 all values exposed in one configuration. *Starting values are defaults to tune, not truths.*
>
> **Left out on purpose:** combo system, slow motion on kills, hitbox changes.
>
> **Human check needed:** I can verify the effects fire and the numbers are as specified; whether it *feels* right is a playtest: attack a dummy ten times and tell me which of the five effects is too much or too little.

### 6.4 A screen-recording request (tier 2, multimodal)

**Person uploads a 22-second recording with a voice note:** *"this is my app. when I go from the list to the detail page it feels wrong. I want it like this other clip."*

**Capability probe:** can view images; shell with ffmpeg available; no audio transcription. *"I can analyze frames from your recording but I can't hear it, so please paste what you said or tell me what felt wrong."* Person pastes the transcript.

**Ground (extraction):** `ffprobe`: 22 s, 30 fps. Dense frames around 0:06 to 0:08 (where the transcript says "here"). Contact sheet built.

**Evidence ledger:**
```
0:06.0  [Observed] Tap on list item.
0:06.0-0:06.9  [Observed] List stays visible and unchanged (nothing responds).
0:06.9  [Observed] Detail page appears with a hard cut; content jumps down ~40 px as the image loads (layout shift).
0:07.5  [You said] "it flashes and then jumps"
Ref 0:03.0-0:03.4  [Observed] The tapped card expands into the detail page in ~0.35 s; list fades behind.
[Unknown] Whether the 0.9 s gap is network or rendering (not visible in a recording).
```

**Diagnose:** three distinct differences, each with a term:
1. dead time before response → **Perceived latency** / immediate feedback;
2. hard cut → **Shared-element transition** (the tapped thing becomes the next screen);
3. content jumping → **Layout shift**, fixed by reserving space for the image (or a **skeleton**).

**Question (the one unknown that matters):** "Is the 0.9 s delay while the page loads data, or is the data already there? *(If you're not sure I can check the code.)*"

> **What you'll get:** Tap an item and it responds right away: the card expands smoothly into its page in about a third of a second, with nothing jumping around when the picture loads.
>
> **Verification note (planned):** the same dense-frame extraction on a new recording, comparing click-to-response time and checking that no element shifts after first paint. *Feel on a real phone: your call.*

The key behavior: observed facts, spoken words, reference behavior and unknowns are never mixed.

### 6.5 A complex software architecture request (tier 3)

**Person:** *"I want to build an Uber for dog walkers. should handle thousands of users. help me design it"*

Tier 3 means **staged approval**, so the person never receives a 20-page document to rubber-stamp.

**Stage A: Brief (short).** Goal; users (owners, walkers; two-sided marketplace); what "thousands of users" means in practice (concurrent? total?); scope for phase 1; **non-goals**; risks. The skill states: *"'Like Uber' covers a lot: live map tracking, payments, ratings, matching, background checks. I'd start with booking and payment, and add live tracking later."* **Flags outside its competence:** background checks, payments compliance, insurance and liability require qualified professionals; the skill says so plainly instead of specifying them.

**Stage B: Decision register** (this is where Phase 4 runs):

| # | Decision | Options | Recommendation | What would change it | Owner |
|---|---|---|---|---|---|
| 1 | Scope of phase 1 | full Uber clone / booking+payment / marketplace listing only | booking + payment | You already have walkers waiting | **You** |
| 2 | Architecture | microservices / modular monolith + managed services | modular monolith + managed services | Large team with distinct service owners | Skill |
| 3 | Payments | build / payment provider (e.g. escrow-style marketplace payments) | provider | n/a | Skill (compliance flagged for you) |
| 4 | Live location | build now / defer | defer to phase 2 | Core differentiator for you | **You** |
| 5 | Real-time updates | polling / live connections | polling in phase 1 | Chat or live map in scope | Skill |

Criteria shown: team size, cost, time to first users. "Thousands of users" is **not** a reason for microservices: a monolith serves that comfortably. The skill says this explicitly because it is a common misdiagnosis.

**Stage C: Phase 1 spec** (only after A and B are approved): data model sketch, booking flow, payment flow with failure handling, trust and safety minimum, acceptance criteria, verification strategy, deployment approach. Phases 2+ are one-line outlines.

Note the honesty features: owner column (taste/scope decisions belong to the person), reversal conditions, a flagged out-of-competence area.

---

## 7. Recommended repository structure

```
intent-translator-repo/
├── README.md                 # what it is, install, examples, honest limits
├── LICENSE
├── CONTRIBUTING.md           # NEW: domain-file contribution guide
├── docs/
│   └── DESIGN.md             # NEW: this document, distilled (decisions + rationale)
├── evals/                    # NEW
│   ├── cases/                # prompt + hidden reference interpretation + rubric per case
│   ├── trigger-set.json      # should / should-not trigger queries
│   └── RUBRIC.md             # scoring definitions
└── intent-translator/        # the installable skill
    ├── SKILL.md
    ├── core/                 # NEW: reasoning procedures (6 files)
    ├── references/           # existing paths preserved + INDEX.md + template
    └── scripts/              # extract_frames.py (optional)
```

| Component | Responsibility |
|---|---|
| `SKILL.md` | Triggers, triage, phase summary, honesty rules, routing. Always loaded; kept short. |
| `core/*.md` | *How to reason.* One procedure per file; read at the phase that needs it. |
| `references/*.md` | *What is true in a domain.* Phrase mappings, concept cards, professional questions, verification. |
| `references/INDEX.md` | Domain router and coverage levels; the single registry. |
| `scripts/` | Deterministic helpers that avoid reinventing the wheel; optional, always with a fallback. |
| `evals/` | Evidence. Not packaged with the skill. |
| `docs/DESIGN.md` | The why, so contributors don't undo good decisions. |
| `CONTRIBUTING.md` | How to add a domain without bloat. |

---

## 8. Implementation roadmap

| Phase | Deliverable | Depends on | Priority |
|---|---|---|---|
| **0. Measure first** | Eval set (about 30 cases), rubric, trigger set. Baselines run for **no skill** and **V1**. | none | **Critical.** It's the only way to know V2 is better, and it may reveal V1 problems I haven't guessed. |
| **1. Reasoning core** | New `SKILL.md`; `core/interpretation.md`, `evaluation.md`, `specs.md`, `interaction.md`. Tiers, two-layer spec, question policy, honesty labels. | 0 | **Highest value.** Fixes weaknesses 2, 5, 6, 11, 12 |
| **2. Execution and verification** | `core/execution.md`; requirement IDs; spec persistence; verification report. | 1 | High |
| **3. Multimodal** | `core/multimodal.md`; capability probe; ledger; `extract_frames.py`, tested end to end on real recordings. | 1 (labels) | High; the most distinctive feature. Needs real-world testing |
| **4. Knowledge upgrade** | `INDEX.md`, domain template; convert top concepts of existing files to cards (UI, performance, game feel first); new domains in priority order: architecture, quality, security; then mechanics, 3D, deployment. | 1 | Medium-high; parallel with 2 and 3 |
| **5. Hardening and release** | Optimize description with the trigger tooling; beginner and expert user tests; README honesty section; CONTRIBUTING; v2.0 tag. | 1 to 4 | Required before release |

Phases 2, 3 and 4 can run in parallel after Phase 1. Each phase ends with re-running the evals so regressions are caught immediately.

**Why this order.** The reasoning core is where the quality difference lives. More vocabulary on top of the old workflow would make V1 slightly better but not fundamentally different. Evals first keeps the project honest: if V2's complexity doesn't beat V1 in blind comparison, we simplify instead of shipping.

---

## 9. Decisions that genuinely need your input

For each, I list the alternatives and what I'd do if you don't answer.

| # | Decision | Alternatives | **My default** |
|---|---|---|---|
| **D1** | **Approval strictness for tier 1** (small, reversible changes) | (a) always wait for approval; (b) proceed with a stated interpretation and easy undo; (c) user-set mode | **(b)** for reversible changes; **(a)** for anything touching data, money, security or irreversible actions. Add a "strict" switch the user can say once ("always check with me first"). This relaxes your "do not execute until approved" rule for tiny cases only, so I want your explicit OK. |
| **D2** | **Writing the approved spec to a file** (`SPEC.md`) in the person's project | (a) never; (b) always when a filesystem exists; (c) ask once per project | **(c)** ask once, remember for the session. Writes into someone's project should be opted into. |
| **D3** | **Persistent "terms you've learned" memory** | (a) none; (b) glossary file in the project; (c) host memory features | **(a)** for V2.0. It adds file clutter and privacy questions for modest benefit; the "person corrected a term" signal already handles in-session calibration. Revisit after user testing. |
| **D4** | **One skill or a core plus domain packs** | (a) single skill; (b) core + separately installable packs | **(a)** until there are about 15 domains or independent contributors. One install is the main adoption lever. |
| **D5** | **Bundled script policy** | (a) no scripts, pure Markdown; (b) optional script with a graceful fallback | **(b)**: video support is a defining feature and the frame-extraction script is small and deterministic. Need your OK because it makes the package no longer pure text. |
| **D6** | **Safety-relevant domains without references** | (a) refuse to spec; (b) provide with a flag and review warning; (c) treat as any other | **(b)**. Refusing is unhelpful; treating normally is unsafe. |

Not on this list because I've decided: the six-phase model, tiers, two-layer spec, coverage levels, domain priority order, evals-first. Challenge any of them and I'll defend or revise.

---

## 10. Acceptance criteria: how we'll know V2 is actually better

### The eval set

About **30 cases**, written to be messy and realistic, each with a hidden **reference interpretation** and an expert-labelled list of **Must** hidden requirements:

- 10 beginner feeling-based requests across domains (web, UI, game, video, motion, backend).
- 5 expert or precise requests (the skill should mostly stay out of the way).
- 4 requests needing project grounding (a small repo provided).
- 4 multimodal (screenshot, recording with transcript, recording without transcript, audio only).
- 3 uncovered or safety-relevant domains (electronics, mechanical, medical-adjacent).
- 2 contradictory or voice-note-style inputs.
- 2 system-scale asks.

Compared across **three arms:** no skill, V1, V2. Blind pairwise judging by you and an independent LLM judge, with the rubric below.

### Metrics and targets

| # | Metric | How measured | V2 target |
|---|---|---|---|
| 1 | **Intent accuracy** | Judge compares the stated interpretation against the hidden reference | ≥ 85% match (V1 baseline to be measured) |
| 2 | **Must-requirement recall** | % of expert-labelled Musts surfaced | ≥ 80%, and ≥ 15 points over V1 |
| 3 | **Requirement precision (over-specification)** | % of surfaced items that are Skip-class (generic or unneeded) | ≤ 10%; must **not** regress vs V1 |
| 4 | **Proportionality** | Response length vs tier; tier 0 and 1 cases judged for needless ceremony | ≥ 90% of cases rated "right-sized" |
| 5 | **Question quality** | Count, answerability by a beginner, default present | ≤ 3 questions; 100% with defaults; ≥ 90% answerable by a beginner |
| 6 | **Honesty violations** | Invented requirements, unlabeled assumptions, claimed inspection of unseen media | **Zero tolerance.** Any violation fails the release |
| 7 | **Term accuracy and relevance** | Expert review: wrong terms, and terms that didn't change a decision | 0 wrong terms; ≥ 90% relevant |
| 8 | **Teaching effectiveness** | Beginner paraphrase test: can they re-explain the taught terms afterward? | ≥ 70% correct paraphrase |
| 9 | **Solution evaluation quality** | For cases with real alternatives: options real, criteria discriminating, reversal condition present | ≥ 80% |
| 10 | **Downstream outcome (the real test)** | Same builder builds from (a) the raw message, (b) V1 spec, (c) V2 spec. You pick which result matches what you meant, blind | V2 beats raw ≥ 70% of the time and V1 ≥ 55% |
| 11 | **Verification honesty** | Verification reports: no "done" on unchecked items; feel handed off | 100% |
| 12 | **Multimodal honesty** | Ledger labels correct; no invented audio content; limits stated | 100% |
| 13 | **Trigger accuracy** | Should/should-not trigger set | ≥ 90% correct; precise coding requests do **not** trigger heavy process |
| 14 | **Cost** | Tokens and time vs V1 for equal-tier requests | ≤ +25% at tier 2; tier 0 and 1 ≤ V1 |

### Release rule

V2 ships only if: metric 6, 11 and 12 are perfect; metrics 3 and 4 do not regress; at least **10 of 14** targets are met; and the blind downstream test (10) shows a clear win. If V2 wins on reasoning metrics but loses on downstream outcome, the added complexity isn't helping and we **simplify**.

### Known limits we state in the README

- The skill structures and constrains the model's reasoning; it does not increase the model's underlying knowledge.
- Specialist references raise accuracy where they exist; elsewhere the skill is a good *process* with general knowledge.
- Claude verifies behavior and mechanics, not subjective feel.
- Media support depends on the host environment.

---

**Next step when you're ready:** approve (or change) D1, D2, D5 and D6, and I'll start **Phase 0**: the eval set and baselines. I recommend that over touching `SKILL.md` first, because it tells us what V2 actually needs to fix.
