# Contributing

Thanks for helping. The most valuable contributions are **accurate domain knowledge**, **real test cases**, and **bug reports where the skill misread a request**.

## Adding or improving a domain

1. Copy `intent-translator/references/_domain-template.md` to `intent-translator/references/<domain>.md`.
2. Write concept cards only for concepts where misapplying them is costly. Every concept needs a *Use when* **and** an *Avoid when*. If you can't write the second, it's a vocabulary item for the phrase table, not a card.
3. Keep it under about 250 lines. Split instead of growing.
4. Add a row to `references/INDEX.md` with an **honest coverage level** (deep, moderate, thin). Don't inflate it.
5. Numbers need a source or the label *starting value*.
6. Add one or two eval cases to `evals/cases/` that exercise the new domain.

### Rules
- **Accuracy over breadth.** One wrong entry costs more trust than ten missing ones.
- **Plain explanations.** The one-line explanation must be understandable without jargon.
- **Safety-relevant domains** (electronics, structural, medical, chemical, legal, financial specifics): contributions are welcome, but the file must state what needs review by a qualified person and must not present itself as implementation-ready.
- **Describe styles by traits**, not by copying a brand's assets.
- No generic best-practice padding. If it wouldn't change what gets built, leave it out.

## Improving the reasoning (`core/`)

Changes to `SKILL.md` or `core/` change how the skill behaves everywhere. Please:

- Explain the failure you saw (include the prompt and the response).
- Prefer explaining *why* a rule matters over adding another MUST.
- Keep `SKILL.md` under about 180 lines and each `core/` file under about 120.
- Re-run the cases in `evals/` that your change could affect and report the result.

## Reporting a problem

Open an issue with: the exact prompt, what the skill did, what it should have done, and the environment (Claude.ai, Claude Code, other). Misreadings of intent, bloated specs, invented requirements, and unlabeled assumptions are all valuable reports.

## Licensing

By contributing you agree your contribution is released under the MIT license.
