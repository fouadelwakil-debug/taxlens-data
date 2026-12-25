# ADR-0009: TAX Lens 2027 design as a per-user presentation layer

- **Status:** Accepted (2026-11-30)
- **Deciders:** Platform owner
- **Related:** FR-UX-06, FR-UX-07, FR-UX-08, NFR-USE-01, NFR-ACC-01, RISK-06

## Context
Each platform grew its own toolbar and header (tsrf `.ex-actions`, reta `.hbtn`, simp/pay story button only), so the product did not read as one platform. The owner approved a new visual direction (prototype: Claude Design canvas "TAX Lens · نموذج الشريط الموحد والحركة") and asked to choose it per user without losing any feature.

## Decision
Ship the design as `web/tl_lux.js`, a presentation layer over the v2 shell, active only when the user's bundle has `ui = "lux"` (set in user management) or the URL has `?lux`.
- It never changes calculations, data, tabs or encryption. It restyles, and it injects one unified header per platform (`.tlx-hero`) whose buttons **click the platform's original controls**. Originals are hidden with `.tlx-dup`, not removed, so every existing handler keeps working.
- One colour system, **60-30-10** (revised 2026-11-30, CR-2026-015): 60% white `#FFFFFF` and background `#F6F8FB`; 30% brand navy `#14306A` and text `#0F1B33` / `#475467` (16:1 and 7.6:1); 10% brand red `#D6202E` for the single primary action. Semantic colours only for meaning: up `#067647`, down `#B42318`, warning `#B54708`. Platform hues (tsrf `#2F6FEB`, reta `#7A5AF8`, simp `#0E9384`, pay `#DC6803`, mon `#D6202E`) identify a platform as a 4 px top stripe and a dot only, never as a background. The navy top bar is the only dark surface. No text on gradients; no gradient numbers.
- Motion is calm: each home card enters once per page view; data refreshes update in place (the earlier blur entrance replayed on every refresh and made cards appear to close and open).
- One motion set: spring press, staggered entrance, count-up, sheet, tilt; everything off under `prefers-reduced-motion`.
- The logo is unchanged.

## Consequences
**Positive.** Zero risk to users on other designs; instant rollback per user; all features retained because the layer proxies the originals.

**Negative / risks.** The layer depends on button labels (`الحكاية`, `التقرير…`, `طباعة / PDF`, `تحديث البيانات`) and on `TLX_INFO`. Renaming those breaks the matching silently, so the anchors are covered by FR-UX-06 in `check_docs.py`, and new buttons must be added to `SLOTS`/`EXTRA` in `tl_lux.js`. One more layer on the monolith (RISK-06).

## Alternatives considered
Rewriting each platform's header (rejected: high regression risk across 62 tabs). Replacing v2 for everyone (rejected: owner wants per-user choice).


## Update 2026-12-01 (CR-2026-044)
The owner approved one design for everyone. `lux` is now the default for every user; `clean` and `pro` are no longer applied. The old look stays as a fallback (`ui=legacy`, `?legacy`, or `localStorage.tl_legacy=1`) for two weeks, then `tl_clean.js`, `tl_clean2.js` and `tl_pro.js` are removed if no issues are reported.


## Update 2026-12-08 (CR-2026-196, preview)
A second layer, `web/tl_lens.js` ("Lens"), follows the same rule: presentation only, opt-in (`?lens`, `localStorage.tl_lens=1`; `?nolens` or the in-page "الشكل الحالي" button returns to the current look without reloading). It adds an executive view on home and an explore view for disposals. Colour rule tightened: brand red `#D6202E` marks the brand only (logo, the 4 px rule beside the page title) and is never used for data or actions; decreases use `#B54708` with ▼, increases `#067647` with ▲. Platform-header KPIs for tsrf open the explore view on their metric. Charts are plain SVG; no new library.

## Update 2026-12-08 (CR-2026-197, preview)
`web/tl_lens_plat.js` extends the Lens layer into Real-Estate Disposals, Tax Facilitation and Payroll: one sticky navigation of six sections with view chips replaces the side list, the group bar and the duplicate page headings. Original tabs are views that the layer clicks, so every feature keeps working; new unified views (trend, alerts, tsrf funnel and forecast, payroll regions map) render in a separate host and hide the original page area while active. Media monitoring and Real-Estate Tax are out of scope for now.

## Update 2026-12-08 (CR-2026-199, preview)
The presentation layer gains a UX and motion module (`web/tl_lens_ux.js`, FR-UX-14) loaded after `tl_lens_plat.js`. Like the rest of Lens it only restyles and regroups what already exists: secondary buttons and floating tools are proxied (the originals keep working), notifications are queued rather than removed, and presentation mode navigates the same home and platform pages. It is off in English, off with `?nolens`, and all motion stops under reduced motion.

## Update 2026-12-08 (CR-2026-200, preview)
Lens is assigned per user through the existing `ui` field of the user bundle (`ui='lens'`) instead of a URL flag, so administrators decide who sees it; no new vault key and no change to encryption. Users who have it can return to the current design for the session; others do not see the switch.

## Update 2026-12-11 (CR-2026-335, CR-2026-336): one design, Intelligence in Motion
The owner chose Intelligence in Motion (`tl_im_*`, on top of `lux`) as the single design. Reason (architect's review): four selectable designs plus two retired ones loaded 16 design files for every user (about 640 KB), 57 files carried design-specific branches, and tests covered only the default look.
- Motion is on for every user and on the sign-in screen; a device remembers only an opt-out (`?nomotion` for one page).
- `ui='current'` (the `lux` design without Motion) is the only fallback, set per user or per group in user management, until 25 Dec 2026.
- Lens is no longer assigned to users (admins can still preview with `?lens`); per-user `legacy` is retired, `?legacy` stays for emergencies.
- `tl_clean.js`, `tl_clean2.js` and `tl_pro.js` are removed; the one rule they applied to everyone (no dark mode) moved to `tl_theme.js`.
- Next step (25 Dec 2026): remove the `current` fallback, the Lens files (`tl_lens*.js`) and the v1 shell, after checking that no other file depends on them.

## Update 2026-12-25 (CR-2026-467): the other designs are gone
The two weeks of the fallback are over and the owner approved the clean-up («تمام نفذ», 25 December 2026).
- **One design.** Intelligence in Motion is on for every user and on the sign-in screen, from the first paint. The admin screens offer no choice of design, for a user or for a group. `ui` in a user's bundle is neither read nor written, and what a device remembered (`tl_im`, `tl_lens*`) is removed when the app opens. A user still on `current` gets Intelligence in Motion at the next sign-in.
- **Lens is removed** (`tl_lens.js`, `tl_lens_plat.js`, `tl_lens_ux.js`), and with it the executive view «الموقف الحالي» that administrators could preview with `?lens`. The files stay in the source repository's history.
- **The switch between two shells is removed** from `build/unlock.js`. It had not run since the second shell became the only one, but at each sign-in it still kept the typed password in the page's memory for a hand-over that never came.
- **What stays, and why.** The first shell's page is the ground the present shell is built on: its menu and buttons press the first shell's own controls, so it is not a separate thing to delete. `app-v2.html` stays as a second name of the same file, because portals, the offline copy, the internal server and the tablets ask for it. The layer `lux` stays: Motion stands on it. `?nomotion` (one page) and `?legacy` (emergency) stay in the address only.
- **Retired requirements** (the numbers are not used again): **FR-UX-08**, **FR-UX-12**, **FR-UX-13**, **FR-UX-14**, **FR-UX-15**, **FR-AN-20**, **FR-ADM-04**.
