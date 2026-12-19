# Changelog

## v2.0.0

Promoted from v2.0.0-beta.1 after a hand check of the key cases in `evals/`. The blind comparison against V1 and no-skill has not been run, so V2's advantage is a design goal, not a measurement.

### Fixed
- The main worked example (in `SKILL.md` and the README) said "I checked: the handler waits…", which could teach the model to claim an inspection it never did when no project is available. It now states the assumption and says it would check the code first if it could see it.

## v2.0.0-beta.1

V2 rebuilds the skill around reasoning rather than vocabulary. Design rationale: `docs/DESIGN.md`. **Status: beta.** The evaluation suite is in `evals/` but the blind comparison against V1 and no-skill has not been run yet.

### Added
- **Triage and four tiers** (direct, light, standard, deep) so the response is sized to the request.
- **Two-layer spec**: a plain-language "What you'll get" for approval, plus a technical Build spec with requirement IDs.
- **Reasoning procedures** in `core/`: interpretation (ambiguous phrases, relevance test for hidden requirements), evaluation (comparing approaches), specs, interaction (question policy, teaching budget), multimodal, execution and verification.
- **Honesty system**: provenance labels (observed, you said, inferred, assumed, unknown), explicit coverage levels per domain, an uncovered/safety-relevant domain rule.
- **Multimodal handling**: capability probe, evidence ledger, per-modality procedures, and `scripts/extract_frames.py` (ffmpeg frame extraction, scene detection, dense windows, timestamped contact sheets).
- **Execution and verification**: frozen spec with IDs, scope discipline, verification report (verified / partial / human check / deviated / not done).
- **Knowledge**: `references/INDEX.md` router with coverage levels, `_domain-template.md`, concept cards (use when / avoid when) in the UI, performance and game-feel files, and new domains: software architecture, quality and debugging, security and privacy, game mechanics, 3D and rendering, deployment and ops.
- **Evals**: 12 cases, rubric, and a 20-query trigger set.
- `CONTRIBUTING.md`, `docs/DESIGN.md`.

### Changed
- `SKILL.md` rewritten as a short router; detailed procedures moved to `core/`.
- Skill description broadened (game mechanics, 3D, architecture, security) and given an explicit skip clause for precise technical requests.
- Existing reference files kept at the same paths and extended with questions-a-professional-asks and verification sections.

### Decisions taken (defaults from the design doc)
- Light tier proceeds with a stated interpretation and an undo phrase, except for data, money, security or irreversible actions, or when the person asks to be checked with first.
- Ask once per project before writing `SPEC.md`.
- No persistent glossary.
- Single skill; the script is optional with a fallback when ffmpeg is missing.
- Safety-relevant domains without references: proceed with a warning and "needs review by a qualified person".

## v1.0.0

Initial release: intent-first workflow, hidden-requirement discovery, term mapping, approval before build, and eight reference files (UI, motion and game feel, performance, data and backend, visual design, video editing, motion graphics, audio).
