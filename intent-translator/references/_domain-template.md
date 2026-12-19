# Domain file template

Copy this to `references/<domain>.md`, fill it in, and add a row to `INDEX.md` (with an honest coverage level). Budget: about **250 lines**. If you need more, split the domain.

The point of a domain file is **judgment, not vocabulary**. A term with no "when not to use" line is a word, not a concept, and belongs in the phrase table only.

```markdown
# <Domain> vocabulary and judgment

One or two sentences: what kinds of requests land here and what people usually get wrong.

## Contents
- Decoding the complaint
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the complaint
| They say | Often means | Term and plain explanation |
|---|---|---|
| "feels slow" | no feedback during work | **Perceived latency**: how fast it *seems*, improvable even if real work takes the same time |

(Fast lookup. Phrases are starting points; confirm against the real situation.)

## Concept cards
(Only the concepts where misapplication is costly: roughly 10 to 30 per domain.)

### <Concept name>
Phrases:     what people say that points here
What:        one plain sentence
Use when:    the conditions where it is the right tool
Avoid when:  the conditions where it is wrong or harmful
Needs:       what must come with it to work (guards, fallbacks, states)
Cost:        what it adds (complexity, performance, maintenance)
Verify:      how to check it works
Related:     neighboring concepts

## Questions a professional asks
Short list of things a specialist would check before building: what fails, what's empty, what's concurrent, who's excluded, what's irreversible. The skill picks only those that apply.

## Common misdiagnoses
Ways this domain's complaints are usually misread.

## How to verify
What can be checked mechanically, and what needs a human ("feel", taste, device).
```

## Rules for contributors

1. **Accuracy over breadth.** One wrong entry costs more trust than ten missing ones. Don't include what you can't stand behind.
2. **Plain explanations.** The one-line explanation must be understandable with no jargon of its own.
3. **Numbers are starting points.** Give a source, or label them *starting value*.
4. **Safety.** If a domain can hurt people (mains electricity, structures, medical, chemical), say what must be reviewed by a qualified person. Don't write "implementation-ready" content for it.
5. **No brand copying.** Describe styles by traits, not by reproducing someone's assets.
6. **Stay in budget.** Split rather than grow.
