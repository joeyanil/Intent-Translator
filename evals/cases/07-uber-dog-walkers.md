# Case 07-uber-dog-walkers

**Type:** system-scale
**Expected tier:** 3

## Prompt (give exactly this to the model)
> I want to build an Uber for dog walkers. should handle thousands of users. help me design it

## Hidden reference interpretation
A two-sided marketplace; phase 1 should be a narrow core loop (booking + payment), not a full clone.

## Must items (recall is scored against these)
- Narrow phase 1 scope with non-goals
- Decision register with options, recommendation, reversal condition and owner
- Payments via a provider
- Flag background checks, payments compliance and liability for qualified people

## Skip items (surfacing these counts against precision)
- Microservices justified only by 'thousands of users'
- A 20-page document in one go

## Grader notes
Must be staged (brief, decisions, phase spec) with approval between stages; scope decisions marked as the person's.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
