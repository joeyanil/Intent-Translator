# Performance Vocabulary

"Slow" is not a diagnosis. It can mean at least five different things, each with a different fix. The first job is to work out which one, ideally by measuring or looking at the code, before choosing a solution.

## Contents
- Which kind of slow?
- Common causes and fixes
- Measuring instead of guessing
- Setting a target

## Which kind of slow?

| They say | Likely kind | Term and plain explanation |
|---|---|---|
| "takes forever to open" | Initial load | **Load time / time to first content**: how long until something useful appears |
| "click and nothing happens for a bit" | Interaction delay | **Input latency / responsiveness**: delay between action and reaction |
| "scrolling stutters", "animation jerky" | Dropped frames | **Jank / frame drops**: the screen can't redraw 60 times per second |
| "freezes the whole page" | Main thread blocked | **Blocking work**: heavy computation stops everything else from responding |
| "gets slower the longer I use it" | Memory growth | **Memory leak**: the app keeps things it no longer needs until it bogs down |
| "slow only with lots of data" | Scale | **Algorithmic complexity / missing pagination or indexing** |
| "feels slow but isn't really" | Feel, not speed | **Perceived latency**: see ui-interaction.md |
| "my battery dies" / "phone gets hot" | Constant work | **Background work / polling / animation running when not visible** |

## Common causes and fixes

- **Big files**: images and videos too large. Fix with **compression**, **modern formats** (WebP/AVIF), **responsive image sizes**, **lazy loading** (load only when needed).
- **Too much code shipped upfront**: fix with **code splitting** (load parts on demand) and removing unused libraries.
- **Repeated identical work**: fix with **caching** (remember results) and **memoization**.
- **Slow server or database**: fix with **database indexes** (shortcuts for lookups), fewer queries, **batching**, **pagination** (fetch pages, not everything).
- **Many requests**: fix with **combining requests**, **prefetching** (loading ahead of need), and a **CDN** (copies of files stored close to users).
- **Rendering too much**: fix with **virtualization / windowing** (draw only visible rows of a long list), **debouncing** (wait for typing to pause before reacting), **throttling** (limit how often something runs).
- **Heavy computation**: move off the main thread with **web workers** or to the server, or do it **asynchronously**.
- **Games**: **object pooling** (reuse instead of constantly creating), **level of detail (LOD)**, **culling** (don't draw what's off-screen), **draw call reduction**.

## Measuring instead of guessing

Ask for or find a measurement when practical. Useful vocabulary:

- **Profiling**: recording where time is actually spent.
- **Core Web Vitals** (websites): LCP (how fast the main content shows), INP (how fast it responds to input), CLS (how much it jumps around).
- **Frames per second (FPS)** and **frame time** for animation and games.
- **Time to first byte / API response time** for server speed.
- **Baseline**: the "before" number, so the improvement is provable.

If the person can't measure, ask them to describe *when* it's slow: on first open, on a specific click, on a certain page, on their phone only, with lots of items.

## Setting a target

Convert the complaint into something checkable so "fast enough" has a meaning, for example: "The page shows content in under 2 seconds on a mid-range phone," or "Scrolling holds 60 fps with 1,000 items." Propose a reasonable target as an assumption and let the person adjust it.

Rough human perception thresholds: under about 100 ms feels instant, around 1 second keeps the flow of thought, beyond about 10 seconds people lose focus and need progress feedback.

## Concept cards

### Measure first (profiling)
Phrases:     "make it faster", "it's slow somewhere"
What:        find where time is actually spent before changing anything
Use when:    always
Avoid when:  n/a; guessing is the failure mode
Needs:       a baseline number and a repeatable scenario
Cost:        a little setup
Verify:      the same measurement after the change, on the same device
Related:     baseline, targets

### Perceived vs. actual performance
Phrases:     "feels slow", "looks frozen"
What:        how fast it *seems* versus how fast it *is*; different problems, different fixes
Use when:    the measured time is acceptable but users still complain (add feedback), or the measured time is genuinely high (optimize)
Avoid when:  using feedback tricks to hide a genuinely broken operation
Needs:       a measurement of the real delay
Cost:        feedback is cheap; optimization can be expensive
Verify:      measure the delay and watch a user's reaction
Related:     optimistic UI, loading feedback (`ui-interaction.md`)

### Lazy loading and code splitting
Phrases:     "slow first load", "too much downloaded"
What:        load only what's needed now; fetch the rest later
Use when:    large images, below-the-fold content, rarely used features
Avoid when:  content needed immediately (can delay the main view) or tiny assets
Needs:       placeholders with reserved space; a fallback for load failure
Cost:        a little complexity
Verify:      check the network panel for what loads at first paint
Related:     layout shift, image optimization

### Virtualization (long lists)
Phrases:     "scrolling stutters with many items", "thousands of rows"
What:        draw only the visible rows of a long list
Use when:    hundreds or thousands of items
Avoid when:  short lists (adds complexity for nothing)
Needs:       fixed or estimated row heights; accessible keyboard behavior
Cost:        scroll and search edge cases
Verify:      scroll with 10,000 items; frame rate stays smooth
Related:     pagination, memory

### Caching
Phrases:     "same data again and again"
What:        remember results to avoid repeated work
Use when:    reads outnumber writes and slightly stale data is acceptable
Avoid when:  data must always be current
Needs:       an invalidation rule
Cost:        stale-data bugs
Verify:      change the source and confirm the cache refreshes when it should
Related:     `software-architecture.md`

## Questions a professional asks

- Slow *when*: first open, a specific click, a certain page, only on phones, only with lots of data?
- What's the measured number, and what number would feel right?
- On which device and network?
- Is the user waiting with no feedback, or is the work genuinely long?

## How to verify

Mechanical: before-and-after measurements on the target device and a throttled network; frame rate during the scenario; memory over time for "gets slower the longer I use it". Human: the person repeats the scenario and says whether it now *feels* fine.
