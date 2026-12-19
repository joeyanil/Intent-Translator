# Deployment and Operations Vocabulary

For "how do I put this online", environments, domains, monitoring, cost and backups. **Coverage is thin**: this file gives vocabulary and the questions to ask, not provider-specific procedures. Prefer asking and managed platforms over bespoke infrastructure, and say plainly when something needs an experienced operator.

## Contents
- Decoding the request
- Core ideas
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the request

| They say | Often means | Term and plain explanation |
|---|---|---|
| "put it online" / "launch it" | Needs hosting | **Hosting / deployment**: running the app on a server others can reach |
| "I don't want to manage servers" | Wants managed | **Managed platform / serverless**: the provider runs the servers; you supply the app |
| "test it before real users see it" | Wants safe testing | **Staging environment**: a copy of production for testing |
| "update without breaking it" | Safe releases | **Deployment pipeline (CI/CD)**, **rollback**: automatic checks and a way to undo a bad release |
| "my own address" | Custom domain | **Domain and DNS**, **HTTPS certificate** (usually automatic on managed platforms) |
| "what if it goes down?" | Reliability | **Monitoring and alerts**, **backups**, **uptime expectations** |
| "how much will it cost?" | Budget fear | **Usage-based pricing**, **free tiers**, **spending alerts** |
| "different settings for testing vs live" | Configuration | **Environment variables**, **separate keys per environment** |

## Core ideas

- **Environments**: local (your computer), staging (rehearsal), production (real users). Never share one database or set of keys between staging and production.
- **Configuration and secrets** live in environment settings, not in code (see `security-and-privacy.md`).
- **Backups only count if restored**: test a restore, don't just schedule backups.
- **Rollback**: know how to return to the previous version quickly before you need to.
- **Monitoring**: at minimum, an alert when the site is down and when errors spike.
- **Cost control**: set spending alerts; understand which usage drives cost (traffic, storage, compute, third-party APIs).
- **Managed first**: for small projects, a managed platform with built-in HTTPS, deploy-from-repository and logs beats custom servers.

## Questions a professional asks

- Who are the users and roughly how many, and where in the world?
- What data is stored, and what would losing it cost?
- Who deploys, and how often?
- What's the monthly budget, and what happens if usage spikes?
- Is there a domain already? Who controls it?
- What compliance or data-location rules apply? *(Flag for qualified people.)*

## Common misdiagnoses

- **Over-engineering infrastructure** (containers, clusters) for a small app a managed platform would run.
- **No staging**, so every change is tested on real users.
- **Backups never restored.**
- **Secrets in the repository.**
- **No spending cap** on usage-priced services.

## How to verify

Mechanical: the live URL loads over HTTPS; a deployment from a clean checkout works; a deliberate bad release is rolled back; a backup is restored into a test environment; an alert fires when the app is stopped. Human: the person owns the domain and billing accounts and can log in to them.

## Boundaries

Large-scale infrastructure, multi-region reliability, regulated hosting and incident response need experienced operators. Say so rather than improvising.
