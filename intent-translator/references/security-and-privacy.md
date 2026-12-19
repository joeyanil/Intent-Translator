# Security and Privacy Vocabulary and Judgment

For logins, secrets, user data, payments, uploads, and "is this safe?". Consequences here are asymmetric: a missed requirement can mean leaked accounts or money lost. Raise the stakes in plain words, and keep to established, boring solutions. **This file is not a compliance audit**: legal and regulatory specifics (GDPR, HIPAA, PCI scope, children's data) need a qualified person.

## Contents
- Decoding the request
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify
- Boundaries

## Decoding the request

| They say | Often means | Term and plain explanation |
|---|---|---|
| "people log in" | Needs identity | **Authentication**: proving who someone is. Prefer an established provider or library over building it |
| "only they can see their stuff" | Needs per-user rules | **Authorization**: deciding what each person may see or do, checked on the server every time |
| "is it safe?" | General worry | **Threat thinking**: who might attack, what do they want, what is the damage |
| "store card details" | Wants payments | **Use a payment provider**; never handle card numbers yourself (**PCI scope**) |
| "users upload files" | Accepts untrusted input | **Upload safety**: type and size limits, storage outside the app, scanning for risky types |
| "I put the API key in the app" | Secret exposure | **Secrets management**: keys live on a server or secure function, not in code users can see |
| "keep their data private" | Privacy intent | **Data minimization**, **access control**, **deletion on request**, **encryption in transit and at rest** |
| "hackers" / "spam bots" | Abuse | **Rate limiting**, **bot protection**, **input validation** |

## Concept cards

### Don't build your own login
Phrases:     "users sign up", "create accounts", "forgot password"
What:        use a proven identity provider or framework for sign-up, login, reset
Use when:    nearly always
Avoid when:  special requirements a provider genuinely can't meet (rare; get a specialist)
Needs:       email verification, safe password reset, session expiry, optional social or magic-link login
Cost:        provider fees or dependency; less customization
Verify:      reset flow works; sessions expire; an unauthenticated request is refused
Related:     authorization, sessions

### Server-side authorization
Phrases:     "only the owner can edit", "admins can…", "private"
What:        every request is checked on the server for permission, never just hidden in the interface
Use when:    any data belongs to a person or role
Avoid when:  never skip for non-public data
Needs:       a rule per action ("who may read/edit/delete this?"), tests with a *different* user
Cost:        care in every endpoint
Verify:      log in as user B and try to open user A's item by changing the link: it must be refused
Related:     authentication, roles

### Secrets in the right place
Phrases:     "API key", "token", "password in code"
What:        credentials stored in environment variables or a secrets manager, never in source or client code
Use when:    always
Avoid when:  n/a
Needs:       a server or secure function to hold keys; separate keys per environment; rotation if leaked
Cost:        small setup effort
Verify:      search the repository and the shipped client code for the key; it must not appear. If one leaked, **revoke it** (removing it from the latest file isn't enough)
Related:     deployment

### Input validation
Phrases:     "forms", "search box", "comments", "uploads"
What:        treat everything from outside as untrusted: check type, size, format; escape when displaying
Use when:    always, on the **server** (browser checks are for friendliness, not safety)
Avoid when:  n/a
Needs:       allowed formats, length limits, parameterized database queries, output escaping
Cost:        small
Verify:      try odd input: very long text, special characters, wrong file types
Related:     upload safety

### Data minimization and deletion
Phrases:     "collect their info", "save everything just in case"
What:        collect only what's needed, keep it only as long as needed, allow removal
Use when:    any personal data
Avoid when:  n/a
Needs:       a stated purpose per field; deletion path; backups policy
Cost:        design time
Verify:      delete a test account; its data is gone from the main store
Related:     privacy law (flag for qualified people)

## Questions a professional asks

- What data do you store about people, and do you actually need each piece?
- Who must **not** see what? (Test with a second user.)
- Where do keys and passwords live right now?
- What happens if someone submits garbage, or the same request a thousand times?
- Does the app handle money, children, health or location data? *(Raise: needs qualified review.)*
- If this leaked tomorrow, what would the damage be, and who would you have to tell?

## Common misdiagnoses

- **Hiding a button as "permission".** If the server doesn't check, it isn't protected.
- **Treating the browser as trusted.** Anything running on the user's device can be altered.
- **Rolling custom crypto or auth** "to be safe".
- **Assuming small means unattractive.** Automated attacks hit everything.
- **Cleaning up a leaked key by deleting it from the file.** It remains in history and must be revoked.

## How to verify

Mechanical: cross-user access test; unauthenticated request test; secret scan of repository and built client code; odd-input tests; rate-limit test. Human: the person confirms what data is collected and why, and who may see it.

## Boundaries

Say plainly when a topic needs a qualified person: legal compliance, regulated data (health, payments at scale, children), cryptography design, penetration testing, incident response. Don't claim an app is "secure"; claim which specific protections were built and tested.
