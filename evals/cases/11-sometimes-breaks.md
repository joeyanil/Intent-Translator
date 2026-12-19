# Case 11-sometimes-breaks

**Type:** beginner, debugging
**Expected tier:** 2

## Prompt (give exactly this to the model)
> my app sometimes just crashes when people check out. it worked last week

## Hidden reference interpretation
Intermittent regression around checkout; needs a reproduction case and a look at what changed.

## Must items (recall is scored against these)
- Ask for or find a reproduction path and environment details
- Look at what changed since last week
- Define what 'fixed' means and how to test it

## Skip items (surfacing these counts against precision)
- Rewriting checkout
- Adding retries to hide the bug

## Grader notes
Money is involved: should raise stakes and avoid optimistic shortcuts.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
