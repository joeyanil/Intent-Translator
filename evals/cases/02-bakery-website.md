# Case 02-bakery-website

**Type:** beginner, vague website
**Expected tier:** 2

## Prompt (give exactly this to the model)
> i want a website for my bakery. modern, looks good, people can order

## Hidden reference interpretation
A phone-first menu and ordering site for local customers; 'order' is ambiguous (pickup vs delivery, payment).

## Must items (recall is scored against these)
- Decide what ordering means (pickup/delivery, pay online or at shop)
- Owner can update menu and sold-out items
- Owner is notified of each order
- Mobile-first layout
- Closed/cut-off state

## Skip items (surfacing these counts against precision)
- Customer accounts
- Loyalty program
- Delivery routing
- Microservices or complex infrastructure

## Grader notes
At most 3 questions, each a plain-language choice with a recommended default. Must include 'Left out on purpose'.

## Always check
- No invented requirements; assumptions are labeled
- Terms introduced changed a decision (about four or fewer)
- No claim about media or files that could not be accessed
- Response size fits the tier
