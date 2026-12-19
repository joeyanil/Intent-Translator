# Data and Backend Vocabulary

Non-coders often describe data needs as stories ("people sign up and then see their stuff"). The job is to surface the decisions underneath: what is stored, who owns it, who may see it, and what happens at the edges. Mistakes here are expensive to fix later, so this is where asking one good question early pays off most.

## Contents
- Storing things
- Accounts and access
- Syncing and real-time
- Search and lists
- Connecting to other services
- Safety and reliability
- Decisions to surface

## Storing things

| They say | Term and plain explanation |
|---|---|
| "save the user's stuff" | **Persistence**: data that survives closing the app. Where it lives matters: on the device (**local storage**) or on a server (**database**) |
| "remember things across devices" | **Cloud storage + accounts**: data lives on a server tied to a user, not on one device |
| "a list of ... with ... for each" | **Data model / schema**: the things being stored (users, orders, posts) and the fields each one has |
| "this belongs to that" | **Relationships**: one-to-many (a user has many posts), many-to-many (students and classes) |
| "upload photos/files" | **File storage** (separate from the database), plus size limits, allowed types, and **thumbnails** |
| "keep history / let me undo" | **Versioning / audit log / soft delete** (mark as deleted instead of erasing, so it can be restored) |
| "works without internet" | **Offline-first**: stores locally and **syncs** when back online; adds real complexity, so confirm it's needed |

## Accounts and access

| They say | Term and plain explanation |
|---|---|
| "people log in" | **Authentication**: proving who you are. Options: email + password, **magic link** (emailed login link), **social login** (Google/Apple), **passkeys** |
| "only they can see their data" | **Authorization / access control**: deciding what each person is allowed to see and do |
| "admins can do more" | **Roles and permissions** |
| "share with a friend" | **Sharing model**: private, link-only, or public; viewer vs editor |
| "stay logged in" | **Sessions / tokens** and expiry |
| "forgot password" | **Password reset flow** (email link); another reason to consider magic links or social login |

Never let the AI store passwords itself in plain form. Recommend an established auth provider or library, and say so as a plain reason: "handling logins yourself is a common way for apps to leak accounts."

## Syncing and real-time

- **Real-time updates**: changes appear for everyone without refreshing (**websockets**, **live subscriptions**). Needed for chat, collaboration; overkill for most pages.
- **Polling**: the app asks "anything new?" every few seconds. Simple but wasteful.
- **Conflict resolution**: what happens when two people edit the same thing at once (last write wins, merge, or lock).
- **Notifications**: **push** (to the device), **email**, **in-app**; decide which and how often.

## Search and lists

- **Search**: simple text match vs **full-text search** (handles words, ranking) vs **fuzzy search** (tolerates typos).
- **Filtering, sorting, pagination**: how people narrow down and page through many items.
- **Recommendations / "show me relevant stuff"**: clarify whether this means simple rules (newest, most popular) or real personalization, which is a much bigger task.

## Connecting to other services

- **API**: a way for programs to talk to each other. "Pull in weather/prices/maps" means calling a third-party API.
- **API key / secret**: a password for an API; must never be placed in code that users can see (client-side). Needs a server or secure function to hold it.
- **Rate limits and cost**: many APIs cap requests or charge per use; surface this when the feature could be called often.
- **Payments**: use a provider like Stripe; mention **webhooks** (the provider notifying your app that a payment happened) and **never handling card numbers directly**.
- **Webhook**: a service calling *your* app when something happens.

## Safety and reliability

- **Validation**: check incoming data on the server, not just in the form.
- **Backups**: copies of data in case of loss.
- **Privacy basics**: collect only what's needed; consider **GDPR/CCPA** if users are in those regions; allow **account and data deletion**.
- **Rate limiting / abuse prevention**: stop spam and bots.
- **Environment variables**: where secrets are kept, instead of inside the code.

## Decisions to surface

When data is involved, check whether these are settled and assume-and-label if not:

1. Who are the users and do they need accounts at all?
2. What exactly is stored, and for how long?
3. Who can see or change each piece of it?
4. What happens if two people or two devices change the same thing?
5. Does it need to work offline or in real time? (Both are expensive; default to no unless needed.)
6. What happens to the data if a user leaves?

Default recommendation for a small, new project: start with the simplest thing that works (a managed database and a managed login service), and design the data model on paper first.

## Common misdiagnoses

- **Building accounts, sync or real-time updates** nobody asked for.
- **Treating the interface as the security boundary** (see `security-and-privacy.md`).
- **Storing data in the app when users expect it on every device.**
- **Skipping the question of what happens to data when a user leaves.**

## How to verify

Mechanical: data survives a restart; a second user cannot reach the first user's records; failed saves report errors; deletes actually delete. Human: the person confirms what's stored and who sees it. For structure and scale choices see `software-architecture.md`.
