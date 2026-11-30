# ADR-0001: Static hosting on GitHub (Pages + public repo)

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
TAX Lens needs to reach users on many devices with no hosting budget and a single maintainer. Data updates are weekly.

## Decision
Host the portal on GitHub Pages (`etax-taxlens.github.io`) and the app and data as files in the public repo `taxlens-data`. Read through the GitHub contents API, which is fresh at once. Fall back to `raw.githubusercontent.com`, which is cached for about 5 minutes.

## Consequences
**Positive.** Zero servers and zero cost. Every publish is a Git commit, so history is a free audit trail and rollback is `git revert`.

**Negative / risks.** The repo is public, so everything must be encrypted (ADR-0002). Availability depends on GitHub. Contents-API rate limits apply to anonymous users (60 req/h per IP) before the raw fallback is used.

## Alternatives considered
A small VPS or cloud function with real authentication. Rejected for cost and operations load. <!-- VERIFY -->
