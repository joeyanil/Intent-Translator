# Intent Translator

**A Claude skill that works out what you actually mean, finds what you didn't know to ask for, and turns it into a precise professional spec you can approve before anything gets built. It teaches you the industry terms as you go.**

> **Status: v2.0.0.** Hand-checked against the key cases in [`evals/`](evals/) (precise requests, audio-only input, uncovered safety-relevant domains, contradictory voice notes). The full blind comparison against V1 and no-skill has **not been run yet**, so quality claims here are design goals, not measurements. Failing cases and feedback are very welcome.

## The problem

You know exactly what you want to *experience*, but not how to say it in engineering or design language:

> "The save button feels slow and I don't want people to think the site froze."

An AI has to guess: a spinner? an animation? a loading message? Some guesses fix the problem, others miss it entirely. And you can't ask for something you don't know exists. Almost nobody tells their builder "use an optimistic update with rollback and a duplicate-submission guard", but that's often the right fix.

## What Intent Translator does

It plays the senior professional you don't have in the room:

1. **Understands** the goal, the felt problem, the audience, and resolves ambiguous words ("alive", "premium", "weak") by asking with concrete examples, not by guessing.
2. **Looks at the evidence** first: your project, files, screenshots, and screen recordings (frames and measured timings where the environment allows).
3. **Diagnoses the real problem**: slow, or just silent? ugly, or just confusing?
4. **Finds hidden requirements that actually matter** (failure, empty states, mobile, security) and says what it left out on purpose.
5. **Compares approaches** when they differ materially and recommends one, with the condition that would change its mind.
6. **Shows you the plan in plain language** ("When you click Save, you'll see…"), teaches the few terms that mattered, and waits for your go.
7. **Builds from the approved spec and verifies honestly**: what was checked, what couldn't be, and what only a human can judge ("does it *feel* right").

It scales itself: a precise request gets done with no ceremony; a vague feature gets a short two-layer spec; a whole-product idea gets staged approvals instead of a 20-page document.

## Example

> **You:** the save button feels slow and i dont want people to think its frozen
>
> **Intent Translator:** I think the real issue is that nothing visibly happens for about a second after Save, so it looks broken. (I'm assuming that for now; if I can see your code I'll check it first and tell you what I actually found.) I'll make the screen show "Saved" immediately and quietly confirm in the background. If saving fails, it goes back and says "Couldn't save, try again" with your text intact. Double-clicks won't save twice.
> "feels slow" → **perceived latency**: how fast it *seems*, which can improve even when the real work takes the same time. "feels instant" → **optimistic UI**: show the result first, confirm after.
> *(This suits a notes app, where failures are rare and reversible. For payments I'd confirm first instead.)* Say "not that" and I'll undo it.

More examples (game feel, a vague website, a system architecture, a screen recording) are in [`intent-translator/core/specs.md`](intent-translator/core/specs.md) and [`core/multimodal.md`](intent-translator/core/multimodal.md).

## Install

**Claude.ai / Claude app:** download `intent-translator.skill` from the [Releases](../../releases) page and upload it under *Settings → Capabilities → Skills* (the exact location depends on your plan and app version; your organization may restrict skills).

**Claude Code:** copy the `intent-translator/` folder into `~/.claude/skills/` (personal) or `.claude/skills/` in your project.

**Optional, for screen recordings:** `ffmpeg` on the machine (and `pip install pillow` for contact sheets) enables `scripts/extract_frames.py`. Without it, the skill asks for screenshots at the key moments instead.

## What it knows

Specialist knowledge lives in [`intent-translator/references/`](intent-translator/references/INDEX.md) and loads only when relevant. Each domain is marked with a **coverage level** so the skill knows how confident to be.

| Domain | Coverage |
|---|---|
| UI and interaction · Performance · Motion and game feel | Deep |
| Game mechanics · 3D and rendering · Visual design · Video editing · Motion graphics · Audio · Data and backend · Software architecture · Quality and debugging · Security and privacy | Moderate |
| Deployment and ops | Thin |
| Robotics, electronics, CAD, mechanical, scientific, medical, legal, financial | Not covered |

For domains that aren't covered, the skill uses its method with general knowledge, **says so plainly**, and marks safety-relevant parameters "needs review by a qualified person". Contributions of real domain files are welcome ([CONTRIBUTING](CONTRIBUTING.md)).

## How it's built

```
intent-translator/
├── SKILL.md          short router: triage, phases, honesty rules
├── core/             how to reason (interpretation, evaluation, specs,
│                     interaction, multimodal, execution + verification)
├── references/       what's true in each domain (+ INDEX with coverage levels)
└── scripts/          extract_frames.py (optional, needs ffmpeg)
evals/                test cases, rubric, trigger set
docs/DESIGN.md        why it's designed this way
```

Design principles:

- **A term must earn its place.** Vocabulary is used only when it changes what gets built (about four terms per response at most).
- **No invented requirements.** Assumptions are labeled; real forks are asked as quick plain-language choices with a recommended default.
- **Approval is on the experience**, not on jargon you can't judge.
- **Honest about senses and limits.** It never claims to have watched a video it couldn't decode or heard audio it couldn't process.
- **Gets out of the way** for precise requests and "just build it".

## Honest limits

- A skill structures and constrains the model's reasoning; it doesn't add knowledge the model lacks. Specialist references raise accuracy where they exist.
- It can verify behavior and mechanics, not subjective feel. It hands feel back to you with a quick check.
- Video and audio support depend on the host environment's tools.
- Numeric defaults (durations, thresholds) are starting values to tune, not truths.

## Evaluation

[`evals/`](evals/) contains 12 realistic cases (beginner and expert, vague and precise, project-grounded, multimodal, contradictory voice notes, and an uncovered safety-relevant domain), a 14-metric rubric with a release rule, and a 20-query trigger set. The plan is a blind comparison of no skill vs V1 vs V2, plus a downstream test: which *build* matches what the author meant. Results will be published when run; until then, treat V2 as unmeasured.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports with the exact prompt and response are the most useful kind.

## License

MIT. See [LICENSE](LICENSE).
