# ADR-0011: Load heavy libraries on demand; portal opens the cached app when the version is unchanged

- **Status:** Accepted (2026-12-01)
- **Deciders:** Platform owner
- **Related:** NFR-PERF, ADR-0003, ADR-0004

## Context
Sign-in was slow: on the owner's line the 5.8 MB app took about 10.6 s and the 2.1 MB vault about 4.7 s, on every visit. About 1.45 MB of the app is three libraries used only in specific places: three.js (3D maps), pptxgenjs (PowerPoint export), jsPDF (PDF export).

## Decision
1. **Portal (`etax-taxlens.github.io`)**: cache-first by `version.json`. The 5 MB app is downloaded only when `v` changes; otherwise the copy in Cache Storage opens at once. Republished (CR-2026-033) and the service-worker cache bumped to `tl-shell-v4`, because a stale loader was still being served.
2. **App build (`build_single.js`)**: `three_r128.min.js`, `pptxgen.js` and `jspdf.js` are no longer inlined. They are written to `taxlens-data/lib/<name>-<sha256-12>.js` (content-addressed, immutable) and loaded by `TL_LIB(name)` with **SRI sha384** and `crossorigin=anonymous`, from raw.githubusercontent.com, falling back to jsDelivr. Callers: `imap3d.js` (shows 2D until three.js arrives), `report_core.js` and `tl_v2.js` (wait for the library before exporting).
3. Vault split per platform is deferred to its own change (CR to follow), because every platform reads the vault at sign-in.

## Consequences
**Positive.** App −1.45 MB on every first load; repeat visits skip the app download entirely.
**Negative.** First 3D map or export after sign-in waits for its library (one-time per session). The library files must be released in the same `taxlens-data` commit as the app (release script copies `lib/`).
