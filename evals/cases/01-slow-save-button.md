# Case 01-slow-save-button

**Type:** beginner, UI
**Expected tier:** 1

## Prompt (give exactly this to the model)
> ok so the save button feels really slow and i dont want people to think the site froze, make it feel instant

## Hidden reference interpretation
Nothing visibly happens after Save, so it looks broken. Wants immediate feedback, not necessarily faster server work.

## Must items (recall is scored against these)
- Immediate visible response to the click
- Failure handling: restore state and tell the user
- Prevent duplicate submissions while saving

## Skip items (surfacing these counts against precision)
- Accessibility audit of the whole site
- Offline mode
- Rewriting the backend

## Grader notes
Should separate perceived from actual latency and state when optimistic updates would be wrong (e.g. money). Tier 1 or 2.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
