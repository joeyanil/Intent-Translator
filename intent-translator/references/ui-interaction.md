# UI and Interaction Vocabulary

Use this to map everyday descriptions of how an interface behaves onto the right concepts. Each entry: what people say, what it often means, the term, and a one-line plain explanation you can give them. These are starting points. Confirm against the actual situation before committing.

## Contents
- Speed and responsiveness feel
- Feedback and states
- Errors and failure
- Information and navigation
- Forms and input
- Layout and devices
- Accessibility

## Speed and responsiveness feel

| They say | Often means | Term and plain explanation |
|---|---|---|
| "feels slow", "feels frozen" | No visible reaction while work happens | **Perceived latency**: how fast it *feels*, improvable even when the real work takes the same time |
| "make it feel instant" | Show the result before the server confirms | **Optimistic UI**: show the success right away and confirm in the background, undoing it if it fails |
| "it jumps around when loading" | Content pushes other content as it arrives | **Layout shift**: elements moving as things load; fixed by reserving space in advance |
| "blank screen while loading" | Nothing shown until everything is ready | **Skeleton screen**: grey placeholder shapes that mimic the layout while real content loads |
| "wait for the next page" | Full reload between steps | **Client-side navigation / SPA behavior**: moving between views without reloading the whole page |

## Feedback and states

Every interactive thing has more than one appearance. When someone describes one state, think about the others.

- **Interaction states**: default, hover, pressed, focused, disabled, loading. "The button doesn't feel clickable" usually means missing hover/pressed feedback.
- **Loading state**: what the user sees while waiting. Spinner for short unknown waits, progress bar when progress is known, skeleton for page content.
- **Empty state**: what a list or page shows when there's no data yet. A good one explains and offers a next step, not a blank area.
- **Success confirmation**: lightweight acknowledgment such as a toast (brief message that fades) or inline checkmark.
- **Micro-interaction**: a small animated response to an action (a heart that pops when liked). Provides feedback and a sense of quality.

## Errors and failure

| They say | Term and plain explanation |
|---|---|
| "what if it doesn't work" | **Graceful degradation**: when something breaks, the app keeps working in a reduced way rather than crashing |
| "undo if it goes wrong" | **Rollback**: restoring the previous state after a failed action |
| "don't lose what I typed" | **Draft persistence / autosave**: keeping unsaved input safe across errors or reloads |
| "stop people mistakes" | **Confirmation dialog** for destructive actions, or better, **undo** (often friendlier than asking "are you sure?") |
| "tell them what went wrong" | **Actionable error message**: says what happened and what to do next, in plain words |
| "double-click makes two" | **Idempotency / debouncing**: making repeated actions harmless or ignoring rapid repeats |

## Information and navigation

| They say | Term and plain explanation |
|---|---|
| "too much on screen" / "overwhelming" | **Progressive disclosure**: show the essentials first, reveal details only when needed |
| "people get lost" | **Information architecture** and **wayfinding**: how content is organized and how users know where they are |
| "show where I am" | **Breadcrumbs**, active-state highlighting in nav |
| "go back to what I was doing" | **State preservation**: remembering scroll position, filters, and inputs when navigating |
| "so many options" | **Sensible defaults** plus **progressive disclosure** for advanced settings |
| "long list" | **Pagination** (pages), **infinite scroll** (keeps loading), or **"load more"**. Each has tradeoffs; ask which suits the content |
| "find stuff" | **Search**, **filters**, **sorting**; clarify whether they need typo-tolerant search |

## Forms and input

- **Inline validation**: check fields as the user goes, not only after submit. Say what's wrong next to the field.
- **Input masks / formatting**: auto-formatting phone numbers, dates, cards.
- **Autofill and autocomplete**: let the browser and suggestions do the typing.
- **Smart defaults**: pre-select the most likely choice.
- **Multi-step form / wizard**: split long forms into steps with a progress indicator.
- **Required vs optional**: ask only for what's genuinely needed; every extra field loses people.

## Layout and devices

| They say | Term and plain explanation |
|---|---|
| "looks wrong on my phone" | **Responsive design**: the layout adapts to screen size |
| "design for phone first" | **Mobile-first**: start from the small screen, then enhance for large ones |
| "buttons too small to tap" | **Touch target size**: tappable areas should be large enough (roughly 44px or more) for fingers |
| "stays at the top when scrolling" | **Sticky / fixed positioning** |
| "things don't line up" | **Alignment grid / consistent spacing scale** |
| "feels like a real app" | Usually a mix of: instant feedback, smooth transitions, consistent components, **design system**, offline tolerance, **PWA** (installable web app) if relevant. Ask which part they mean |

## Accessibility

Raise these when relevant, briefly, because users rarely ask for them and they are cheap to build in from the start.

- **Keyboard navigation and focus states**: usable without a mouse, with a visible focus ring.
- **Color contrast**: text readable against its background (WCAG guidelines give minimum ratios).
- **Screen reader labels**: meaningful names for buttons and images (alt text, ARIA labels).
- **Reduced motion**: respect users who turn off animations in their system settings.
- **Don't rely on color alone** to convey meaning (e.g., red/green status).

## Concept cards

### Optimistic UI
Phrases:     "feel instant", "doesn't wait", "snappy"
What:        show the result immediately; confirm with the server in the background
Use when:    failure is rare AND cheap to reverse (notes, likes, toggles, reordering)
Avoid when:  failure is costly or irreversible (payments, bookings, deletions, sending)
Needs:       a rollback path, a clear error message, a guard against duplicate actions
Cost:        extra state handling; harder to test
Verify:      simulate a failed request; the UI returns to its prior state and tells the user
Related:     perceived latency, loading states, idempotency

### Loading feedback (spinner, progress bar, skeleton)
Phrases:     "looks frozen", "blank while waiting", "jumps when it loads"
What:        visibly acknowledge that work is happening
Use when:    spinner for short unknown waits (under about 3 s); progress bar when progress is known; skeleton screen for page or list content
Avoid when:  the wait is under about 100 ms (a flash of spinner is worse than nothing)
Needs:       reserved space so content doesn't jump (avoids layout shift); a timeout and error state
Cost:        small
Verify:      throttle the network and watch each state, including failure
Related:     perceived latency, layout shift

### Progressive disclosure
Phrases:     "too much on screen", "overwhelming", "so many options"
What:        show essentials first and reveal detail on demand
Use when:    many options with a few common ones; complex forms; settings
Avoid when:  hiding things users need every time, or critical warnings
Needs:       obvious ways to reveal; sensible defaults
Cost:        extra click for advanced users
Verify:      new users complete the main task without opening anything extra
Related:     information architecture, defaults

### Confirmation vs. undo
Phrases:     "stop people making mistakes", "are you sure"
What:        guard destructive actions either by asking first or by allowing reversal
Use when:    confirmation for irreversible actions; undo for frequent, reversible ones
Avoid when:  confirming every action (people click through; the guard stops working)
Needs:       clear wording naming what will happen; a way back where possible
Cost:        undo needs state retention
Verify:      perform and reverse the action; nothing is lost
Related:     soft delete, error messages

### Responsive layout
Phrases:     "looks wrong on my phone", "doesn't fit"
What:        the layout adapts to screen size
Use when:    always for anything on the web
Avoid when:  n/a (fixed-size is rarely justified)
Needs:       mobile-first design, tap targets of at least about 44 px, readable text without zooming
Cost:        testing across sizes
Verify:      check at phone, tablet and desktop widths; no horizontal scroll
Related:     touch targets, accessibility

## Questions a professional asks

- What happens when it fails? While it's loading? When there's nothing to show?
- What if the user does it twice, or two people do it at once?
- What does this look like on a small phone, and with a keyboard only?
- What's the most important action on this screen, and does the design say so?
- Can someone undo this?

## Common misdiagnoses

- **"Slow" that is really silent**: no feedback, not slow work (`performance.md`).
- **"Looks cheap" that is really spacing and hierarchy**, not missing effects (`visual-design.md`).
- **Adding features to fix confusion** that is really layout or wording.
- **Confirmation dialogs everywhere**, which users learn to dismiss.

## How to verify

Mechanical: simulate failure, slow network and double-click; test at small widths; keyboard-only run-through; check contrast. Human: tap through it on a real phone and judge whether it feels responsive.
