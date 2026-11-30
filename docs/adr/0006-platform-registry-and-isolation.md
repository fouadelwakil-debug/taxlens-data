# ADR-0006: Platform registry and per-platform key isolation

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
New platforms (simp, pay, mon) were added after the first two and more are expected.

## Decision
A `PLATFORMS` registry in the shell lists id, names, description and mark. Each platform has its own `<section id="plat-<id>">`, its own data ids, its own encryption key and its own vault entry. Platforms share chrome (header, filters, identity) but never data tables.

## Consequences
**Positive.** Adding a platform does not change others. Permissions are granted per platform.

**Negative / risks.** Some cross-platform features (lead story, home summary, monitoring) need several keys at once and are an exception to strict isolation.

## Alternatives considered
One shared dataset with row-level filtering (impossible without a server).
