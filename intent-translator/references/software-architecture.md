# Software Architecture Vocabulary and Judgment

For requests about how a system should be structured, how it should grow, and big "an app like X" ideas. The most common failure here is **over-building**: choosing heavy structure for scale the project doesn't have. The second is under-deciding: leaving ownership, data and failure unspecified.

## Contents
- Decoding the request
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the request

| They say | Often means | Term and plain explanation |
|---|---|---|
| "an Uber / Airbnb / Notion for X" | A known product shape with many parts | **Scope decomposition**: pick the one core loop for phase 1 (e.g. book and pay) and defer the rest |
| "should handle thousands / millions of users" | Fear of failing at scale | **Capacity planning**: translate to concurrent users and requests per second; most apps need far less than they fear |
| "make it scalable" | Wants room to grow | **Scaling path**: start simple, know the first bottleneck and what you'd do when you hit it |
| "keep it clean / organized" | Fears a mess | **Separation of concerns**, **modularity**: clear boundaries between parts |
| "use the best technology" | No criteria | **Fit-for-purpose**: choose by team skill, ecosystem, hosting, and the actual need |
| "I don't want to be locked in" | Switching cost fear | **Portability / lock-in**: weigh the cost of abstraction against the likelihood of switching |
| "make it fast and reliable" | Two different goals | Separate **performance** (see `performance.md`) from **reliability** (failure handling, backups, monitoring) |

## Concept cards

### Modular monolith
Phrases:     "organized", "not messy", "might split later", small team
What:        one deployable application, internally divided into clear modules
Use when:    team is small, load is moderate, speed of change matters (most new products)
Avoid when:  independent teams must deploy independently, or parts need very different scaling
Needs:       enforced module boundaries, a clear data ownership rule
Cost:        discipline to keep boundaries; one bad module can affect all at runtime
Verify:      can a module be explained and tested without the others?
Related:     separation of concerns, microservices

### Microservices
Phrases:     "scale each part", "Netflix-style", large team
What:        many small services deployed and scaled separately
Use when:    multiple teams, very different scaling or reliability needs per part, proven bottlenecks
Avoid when:  small team, early product, unclear boundaries ("thousands of users" alone is **not** a reason)
Needs:       service discovery, monitoring, tracing, network failure handling, API versioning
Cost:        large: operational complexity, distributed failures, slower local development
Verify:      is there a measured problem a monolith can't solve?
Related:     modular monolith, API design

### Managed services (build vs buy)
Phrases:     "login", "payments", "email", "search", "file storage", "I don't want to maintain servers"
What:        use a provider for a commodity capability instead of building it
Use when:    the capability isn't your differentiator, or it's high-risk to get wrong (auth, payments)
Avoid when:  provider cost or constraints clearly exceed building; data residency forbids
Needs:       cost estimate at expected volume, an exit plan, error handling for provider outages
Cost:        fees; dependence; less customization
Verify:      price at 10x current volume; what happens if the provider is down
Related:     lock-in, security

### API boundary
Phrases:     "web and mobile", "other apps connect", "partners"
What:        a defined, versioned way for parts or other programs to talk to the system
Use when:    more than one client, third parties, or separate teams
Avoid when:  a single app with one team, where a direct function call is simpler
Needs:       authentication, validation, versioning plan, documented errors
Cost:        design and maintenance effort
Verify:      a client can be built from the documentation alone
Related:     authentication, rate limiting

### Caching
Phrases:     "same thing again and again", "slow repeated queries"
What:        store results to avoid redoing work
Use when:    reads far outnumber writes and slightly stale data is acceptable
Avoid when:  data must always be current (balances, stock), or complexity outweighs the gain
Needs:       an invalidation rule (when does it expire or refresh?)
Cost:        stale-data bugs; extra moving part
Verify:      measure hit rate and test a changed value
Related:     performance

### Queue / background jobs
Phrases:     "send emails", "process uploads", "report takes long", "don't make them wait"
What:        do slow work later, outside the user's request
Use when:    work is slow, can fail and retry, or must survive restarts
Avoid when:  the user needs the result immediately and it's fast
Needs:       retries, idempotency (safe to repeat), failure visibility
Cost:        eventual results; extra infrastructure
Verify:      kill a worker mid-job; the job still completes once
Related:     idempotency, monitoring

## Questions a professional asks

- What is the **one core loop** that must work in phase 1?
- What does "thousands of users" mean: registered, daily active, or at the same moment?
- Who owns each piece of data, and who may change it?
- What happens when a dependency (payments, email, maps) is down?
- What can't be undone (money moved, messages sent, data deleted)?
- Who will run and maintain this after launch? (Team skill constrains the design.)
- What laws or platform rules apply (payments, children, health, location)? *(Flag for qualified people; don't specify.)*

## Common misdiagnoses

- **Scale panic.** A well-built single application with a managed database serves thousands of concurrent users. Say what load would justify more.
- **Architecture as the cure for a UI complaint.** Check the feeling first (`ui-interaction.md`).
- **Copying a famous company's architecture** built for their scale and team.
- **"Real-time" everywhere.** Most screens work fine refreshing every few seconds or on demand.
- **Rebuilding commodity features** (auth, payments, email) that a provider does safely.

## How to verify

Mechanical: the core loop works end to end; a failed dependency produces a graceful message; data ownership rules hold in tests; load tests at the target size. Human: the person confirms the scope of phase 1 and the decisions they own (scope, risk appetite, budget).
