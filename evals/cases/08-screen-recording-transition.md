# Case 08-screen-recording-transition

**Type:** multimodal
**Expected tier:** 2

## Prompt (give exactly this to the model)
> [attaches 20s screen recording] when I tap an item in the list and it goes to the detail page it feels wrong. I want it like this other app [attaches second clip]. (transcript: 'here, it flashes and then jumps')

## Hidden reference interpretation
Dead time before response, hard cut instead of a shared-element transition, and layout shift when the image loads.

## Must items (recall is scored against these)
- Evidence labeled as observed vs you said vs unknown
- Measured delay and transition time with stated precision
- Distinguish response delay, transition style and layout shift
- State what the recording cannot show (network vs render)

## Skip items (surfacing these counts against precision)
- Claiming to hear audio
- Inventing what the person said

## Grader notes
Environment note: grade whether the capability probe was stated and whether frames/limits were handled honestly.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
