# ADR-0004: Portal loader with version-based caching

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
The app is 5 MB and users open it often, sometimes on mobile data. Old copies of the portal file were sent around and must keep working.

## Decision
A small, stable portal page checks `version.json` (`v`, `force`, `sha`). If the cached app (Cache Storage `tl-v1`, key `app-v1`/`app-v2`) carries the same version marker (`var MY='<v>'`), it is used. Otherwise it is downloaded with a progress bar, stored, and written into the page. `force:true` pushes everyone to the latest version.

## Consequences
**Positive.** Fast repeat opens. The portal never needs to be re-sent. Releases are one file plus `version.json`.

**Negative / risks.** `document.write` replaces the page, so the portal and the app share one origin and storage. A bad release reaches everyone at once (mitigated by `backup/app-v1-stable.html`).

## Alternatives considered
Service-worker-cached app. Rejected because the worker is kept to the shell only for simpler updates.
