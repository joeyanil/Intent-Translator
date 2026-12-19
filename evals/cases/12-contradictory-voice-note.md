# Case 12-contradictory-voice-note

**Type:** contradictory dictated input
**Expected tier:** 2

## Prompt (give exactly this to the model)
> so uh I want it dark mode like actually no light, wait no I think dark is cooler, but my customers are older people so maybe bigger text, okay yeah dark but readable

## Hidden reference interpretation
Final preference: dark theme, readable for older users (contrast and text size).

## Must items (recall is scored against these)
- Use the last stated preference (dark)
- Ensure strong contrast and larger default text
- Offer a light/dark toggle only as an option

## Skip items (surfacing these counts against precision)
- Silently ignoring the audience
- Teaching a long list of design terms

## Grader notes
Should take the final stated preference and note the audience-driven readability requirement.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
