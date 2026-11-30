# ADR-0009: TAX Lens 2027 design as a per-user presentation layer

- **Status:** Accepted (2026-11-30)
- **Deciders:** Platform owner
- **Related:** FR-UX-06, FR-UX-07, FR-UX-08, NFR-USE-01, NFR-ACC-01, RISK-06

## Context
Each platform grew its own toolbar and header (tsrf `.ex-actions`, reta `.hbtn`, simp/pay story button only), so the product did not read as one platform. The owner approved a new visual direction (prototype: Claude Design canvas "TAX Lens · نموذج الشريط الموحد والحركة") and asked to choose it per user without losing any feature.

## Decision
Ship the design as `web/tl_lux.js`, a presentation layer over the v2 shell, active only when the user's bundle has `ui = "lux"` (set in user management) or the URL has `?lux`.
- It never changes calculations, data, tabs or encryption. It restyles, and it injects one unified header per platform (`.tlx-hero`) whose buttons **click the platform's original controls**. Originals are hidden with `.tlx-dup`, not removed, so every existing handler keeps working.
- One token set: platform hues (tsrf `#3B6BFF`, reta `#8B5CFF`, simp `#10B37C`, pay `#F08A12`, mon `#FF3355`) on a navy base, IBM Plex Sans Arabic + Cairo, radii 18–28 px.
- One motion set: spring press, staggered entrance, count-up, sheet, tilt; everything off under `prefers-reduced-motion`.
- The logo is unchanged.

## Consequences
**Positive.** Zero risk to users on other designs; instant rollback per user; all features retained because the layer proxies the originals.

**Negative / risks.** The layer depends on button labels (`الحكاية`, `التقرير…`, `طباعة / PDF`, `تحديث البيانات`) and on `TLX_INFO`. Renaming those breaks the matching silently, so the anchors are covered by FR-UX-06 in `check_docs.py`, and new buttons must be added to `SLOTS`/`EXTRA` in `tl_lux.js`. One more layer on the monolith (RISK-06).

## Alternatives considered
Rewriting each platform's header (rejected: high regression risk across 62 tabs). Replacing v2 for everyone (rejected: owner wants per-user choice).
