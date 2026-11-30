# ADR-0003: Single-file application bundle

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
Early versions were HTML files sent to users. Later two dashboards were merged into one portal.

## Decision
Build all pages, libraries, styles and embedded images into one HTML file (`app.html`, about 5.2 MB) using `build_single.js`.

## Consequences
**Positive.** One artifact to cache, version and roll back. Works offline after first load.

**Negative / risks.** 95 inline scripts share global `window.TL_*` state. There is no module boundary, tree-shaking or unit test harness. Any change risks side effects (RISK-06). Sources are outside Git (RISK-01).

## Alternatives considered
A multi-file SPA with a bundler (Vite). Recommended as a future migration; see roadmap.
