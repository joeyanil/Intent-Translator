# Domain index

Route a request to **at most three** files. Requests often span domains: "my short feels boring" touches video editing, motion graphics and audio.

## Coverage levels (they set your confidence)

- **Deep**: concept cards with conditions and tradeoffs. Speak with confidence.
- **Moderate**: solid vocabulary and diagnosis. Confident on common cases; flag edge cases.
- **Thin**: vocabulary mostly. Say so plainly ("I know the vocabulary here but not the finer tradeoffs") and prefer asking.
- **None**: general knowledge only. Say so. For safety-relevant fields also recommend review by a qualified person.

## Router

| Domain file | Use when the person talks about | Coverage | Not covered |
|---|---|---|---|
| `ui-interaction.md` | buttons, forms, loading, feedback, navigation, "feels like a real app", responsive layout, accessibility | **Deep** (cards) | native mobile platform conventions, complex data tables |
| `performance.md` | "slow", "laggy", "freezes", "heavy", battery, load time | **Deep** (cards) | database tuning internals, GPU profiling |
| `motion-and-game-feel.md` | animation feel, easing, "snappy/floaty", hit impact, juice, controls feel | **Deep** (cards) | physics engine internals |
| `game-mechanics.md` | movement, jumping, collision, physics, input handling, enemy behavior, level design | Moderate | netcode, procedural generation, engine-specific APIs |
| `3d-and-rendering.md` | lighting, shadows, materials, "looks realistic", global illumination, cameras, real-time vs offline | Moderate | modeling and rigging workflows, shader authoring |
| `visual-design.md` | "looks cheap/messy/boring", color, type, spacing, style direction | Moderate | brand identity strategy, illustration technique |
| `video-editing.md` | hooks, pacing, cuts, captions, framing, color grading, platform formats | Moderate | VFX compositing, multi-cam workflows |
| `motion-graphics.md` | animated text, explainers, promos, kinetic type, beat-synced graphics, overlays | Moderate | character animation, 3D motion design |
| `audio-and-sound.md` | voice, music, effects, "sounds flat/muddy/cheap", loudness | Moderate | music composition, studio recording |
| `data-and-backend.md` | saving things, accounts, syncing, search, APIs, payments, "where does it store stuff" | Moderate | database internals, distributed data |
| `software-architecture.md` | "how should this be structured", scale, build vs buy, monolith vs services, big idea apps | Moderate | specific cloud vendor design, regulated industries |
| `quality-and-debugging.md` | "it sometimes breaks", bugs, testing, regressions, "how do I know it works" | Moderate | formal verification, security testing |
| `security-and-privacy.md` | logins, secrets, user data, payments safety, uploads, "is this safe" | Moderate | compliance audits, cryptography design, incident response |
| `deployment-and-ops.md` | hosting, going live, environments, domains, monitoring, cost, backups | Thin | Kubernetes and large-scale infrastructure |

## Not covered at all (use the uncovered-domain rule in `SKILL.md`)

Robotics, electronics, CAD and mechanical design, scientific simulation, structural or medical topics, legal and financial specifics. Use the method (understand, diagnose, ask), say there's no specialist reference, mark safety-relevant parameters "needs review by a qualified person", and invite contributions (`CONTRIBUTING.md`).

## How the files are structured

Files that reached "Deep" follow `_domain-template.md`: phrase-to-meaning tables for fast lookup, **concept cards** that carry judgment (when to use, when not to), **Questions a professional asks** for hidden-requirement discovery, **Common misdiagnoses**, and **How to verify**. Moderate and thin files contain at least the first and last of these as they are upgraded.
