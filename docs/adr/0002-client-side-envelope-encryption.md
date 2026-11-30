# ADR-0002: Client-side envelope encryption

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
Data is stored in a public repo. Different teams must see only their platforms. There is no server to enforce access.

## Decision
Each platform blob is encrypted with its own random AES-256-GCM key. Each user gets a *bundle* that holds the keys they are allowed to use (plus admin key, tokens, screens and features). The bundle is encrypted with a key derived from their password: PBKDF2-SHA256, 200,000 iterations, per-user salt. Users are indexed by `SHA-256("tl:"+username)` so usernames are not published.

## Consequences
**Positive.** Confidentiality holds even if every file is downloaded. Access is changed by re-wrapping keys, not by re-encrypting data.

**Negative / risks.** Strength depends entirely on password quality: an attacker can run offline guessing against a downloaded vault. Revoking a user does not revoke keys they already saw, so true revocation requires rotating the platform key. There is no server-side rate limit on guessing.

## Alternatives considered
Server-side auth (rejected, see ADR-0001). A shared password per platform (rejected: no per-user revocation).
