# Specifications: tiers, layers and examples

Read this for phase 5 when producing a tier 1 to 3 response. The goal is to remove ambiguity, not to create paperwork. The test for every sentence: *if I deleted it, would the builder have to guess something that matters?* If not, delete it.

## Contents
- The two layers
- Tier templates
- Requirement IDs and acceptance criteria
- Examples: UI complaint, game feel, vague website, system architecture

## The two layers

| Layer | Reader | Content | Approval |
|---|---|---|---|
| **What you'll get** | The person | Plain-language behavior and outcome: "When you click Save, the screen updates immediately. If it can't save, it goes back and tells you." Their assumptions. What was left out. | **This is what they approve.** |
| **Build spec** | The builder, and curious experts | Requirements with IDs, acceptance criteria, approach, constraints, verification | Visible and correctable by experts |

Why two layers: a beginner approving "optimistic UI with rollback and idempotency guards" is approving words they can't evaluate. Approving "it feels instant, and if saving fails you'll see a message and your text will still be there" is checking real behavior against their intent. For an expert user, skip layer one and work at the Build spec level.

## Tier templates

### Tier 1: Light (inline, 2 to 4 lines)

Interpretation, what you'll do, one term if it changed a decision, the undo phrase. Natural-language assumptions in parentheses. No headings.

### Tier 2: Standard (about one phone screen)

```
**What I understood**
One or two sentences: the goal and the real problem. (Evidence noted if grounded.)

**What you'll get**
Plain-language behavior, in the order the person will experience it.

**Your words → the term**   (budget: about four, only those that changed a decision)
- "feels slow" → **Perceived latency**: how fast it *seems*, improvable even when the real work takes the same time.

**Build spec**
R1 ... with acceptance: ...
R2 ...

**Assumptions**   tagged Assumed / Inferred where non-obvious
**Left out on purpose**   Coulds, offered
**Need your call**   only real forks, with a recommended default
```

### Tier 3: Deep (staged, approve each stage)

- **Stage A, Brief:** goal, users, scope for phase 1, **non-goals**, key risks, items outside the skill's competence flagged for qualified people.
- **Stage B, Decision register:** each major decision as a row: options, recommendation, what would change it, **owner** (You or Skill). Evaluate per `core/evaluation.md`.
- **Stage C, Phase spec:** Phase 1 in full (data model sketch, flows with failure handling, acceptance criteria, verification strategy, deployment approach). Later phases as one-line outlines.

Never hand over a long document for a rubber stamp. Staged approval keeps the person in control of the decisions that are theirs.

## Requirement IDs and acceptance criteria

Every Build spec item gets an ID (R1, R2…) and an acceptance line phrased as something checkable, even if checking is a human action. IDs make scope control and verification mechanical (`core/execution.md`).

Weak: "R1 The save should feel fast."
Strong: "R1 After a click on Save, the saved state shows within 100 ms; acceptance: measured in a test or recording."

Where a value is a starting point rather than a truth (durations, sizes, thresholds), say *starting value, tune to taste*.

## Example A: UI complaint in an existing project (tier 1 to 2)

**Person:** the save button feels slow and i dont want people to think its frozen.

**Grounded finding (Observed):** the click handler awaits a 0.9 s API call with no visible response. **Diagnosis:** mostly a *perceived* latency problem (silence), not slow work.

**Options:** A feedback only; B optimistic update; C speed up the endpoint. Deciding factors: consequence of failure, complexity, how fast it feels. This is a notes app: failures are rare and reversible.

> **Recommendation:** A + B. *If a failed save could lose money or irreversible data, I'd use A only.* C is a separate optional task.
>
> **What you'll get:** Click Save and the screen shows "Saved" immediately. If something goes wrong it returns to how it was and says "Couldn't save, try again"; your text is still there. Clicking twice won't save twice.
>
> **Terms:** "feels slow" → **perceived latency**; "feels instant" → **optimistic UI**: show the result first, confirm in the background.
>
> **Build spec:** R1 saved state within 100 ms of click. R2 on failure, restore previous state and show a retry message; the edited text is preserved. R3 ignore repeat clicks while a save is in flight. R4 reuse the project's existing toast component.

## Example B: game feel (tier 2)

**Person:** the sword attack feels weak, enemies just kind of take it.

**Ground:** attack is 12 frames, damage applies instantly, no hit reaction, one sound. So missing impact feedback and no enemy reaction are *Observed*. Hit detection isn't evidenced, so leave it out.

**One question, since evidence can't settle it:** "When it feels weak, is it A: nothing happens on screen when it connects, B: the enemy doesn't react, or C: the damage number feels too small? *(Your project looks like A and B; I'll plan for those unless you say C.)*"

> **What you'll get:** When the sword lands: a tiny freeze, a flash on the enemy, a small screen shake, a layered impact sound, and the enemy staggers back. All adjustable from one settings block.
>
> **Terms:** the freeze → **hit stop**: pausing the action for a few frames so the hit registers. The stagger → **hit reaction**.
>
> **Build spec** (*starting values, tune to taste*): R1 hit stop 3 to 6 frames at 60 fps. R2 hit flash 2 to 3 frames. R3 camera shake scaled to damage, with a reduced-motion setting. R4 stagger with knockback. R5 two-layer impact sound with slight pitch variation. R6 all values in one config.
>
> **Left out on purpose:** combo system, slow motion on kills, hitbox changes.
>
> **Human check needed:** I can verify effects fire at the specified values. Whether it *feels* right is a playtest: attack a dummy ten times and tell me which of the five effects is too much or too little.

## Example C: vague website request (tier 2)

**Person:** i want a website for my bakery. modern, looks good, people can order

Hidden requirements that pass the test: what "order" means, how the owner updates the menu, how the owner learns of an order. Left out: accounts, loyalty, delivery routing.

Three questions, each expensive to get wrong, each with a default: pay online or at pickup *(start with pickup)*; pickup only or delivery *(pickup)*; who edits the menu *(you, from your phone)*.

> **What you'll get:** A phone-first site with your menu and photos. A customer picks items, chooses a pickup time and places the order. You receive a message with the order and they get a confirmation. You can change the menu and mark items sold out from your phone.
>
> **Build spec:** R1 menu (items, prices, photos, sold-out state). R2 order flow with pickup slots and a daily cut-off. R3 owner notification per order. R4 owner menu admin. R5 mobile-first, accessible contrast and tap sizes. R6 closed state ("we're closed today; order for tomorrow").

Note what didn't happen: no databases or APIs mentioned unless the person is technical; no invented features.

## Example D: system architecture (tier 3, Stage B excerpt)

**Person:** I want to build an Uber for dog walkers. should handle thousands of users.

| # | Decision | Options | Recommendation | Would change if | Owner |
|---|---|---|---|---|---|
| 1 | Phase 1 scope | full clone / booking + payment / listings only | booking + payment | walkers already waiting for live tracking | **You** |
| 2 | Architecture | microservices / modular monolith + managed services | modular monolith + managed services | large team with distinct service owners | Skill |
| 3 | Payments | build / provider | provider | n/a | Skill (compliance flagged for you) |
| 4 | Live location | now / defer | defer to phase 2 | it is the core differentiator | **You** |

"Thousands of users" is not a reason for microservices; a monolith serves that comfortably. Say this explicitly. Flag background checks, payments compliance and liability as needing qualified professionals instead of specifying them.

## Example E: screen-recording request

Worked in `core/multimodal.md`.
