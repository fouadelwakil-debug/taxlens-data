# ADR-0018: Move the app to its own repository, separate from data publishing

- **Status:** Proposed (2026-12-10), after ADR-0017 is live
- **Deciders:** Platform owner
- **Related:** RISK-02, ADR-0001, ADR-0004, ADR-0017, CR-2026-315

## Context
Admins publish data from inside the app with a fine-grained GitHub token that can write any file in `taxlens-data`, including `app.html` and `lib/`. ADR-0017 makes a replaced app refuse to run, but the same token can still delete or overwrite the app and its libraries, which stops the platform for everyone until a revert. GitHub push rules that block paths are not available for public repositories on the current plan.

## Decision (proposed)
1. Create a public repository `taxlens-app` holding `app.html`, `app-v2.html`, their `.sig` files, `lib/` and `version.json`.
2. Point the portal (`API`, `RAW`, `VURL`, pinned paths), the app's version check (`tl_version.js`) and the library loader bases (`build_single.js`) to `taxlens-app`.
3. Admin bundles keep a token for `taxlens-data` only (vault, sidecar data, story audio). Releases use a separate token held by the owner, or the release session's own access, for `taxlens-app`.
4. Keep the last app in `taxlens-data` for one release cycle so old portals keep working, then remove it.

## Consequences
**Positive.** A leaked admin token can touch data only; the app and its libraries are out of its reach.
**Negative.** One more repository and one more token; the release steps and the runbook change; the move must be timed with a portal update.

## Alternatives considered
- **Make `taxlens-data` private and use push rules:** the app and data are read anonymously by every user; a private repository would need a server or tokens on every device.
- **Do nothing beyond ADR-0017:** acceptable short term; the remaining risk is availability, not confidentiality.
