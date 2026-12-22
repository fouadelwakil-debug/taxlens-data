# Intelligence in Motion: the opt-in design

Status: live, opt-in per user. Decision record: ADR-0009 (design system). Requirements: FR-UX-17 to FR-UX-28.

## What it is

A third, independent look for the whole platform, built as a CSS and motion layer on top of the current app. Nothing in the data, keys, permissions or business logic changes. Identity: large type and one red signal line; where a page has data the line is the real series (the home stage shows the first platform's 12-week series). No lens artwork, no WebGL.

Every rule is scoped to `html[data-im="1"]`, so a user without the design gets the current app unchanged.

## How a user gets it

| Path | Who | Effect |
|---|---|---|
| Admin > user form > Design > "Intelligence in Motion" | assigned user | on after sign-in, remembered on that device for the sign-in screen |
| Admin > group > apply to members | group members | same as above |
| `?motion` in the address | admins only | preview for this device |
| `?nomotion` in the address | anyone | off for this page |

The assignment travels in the user bundle field `ui` (`motion`); it is a display preference, not a permission (rule 2 is untouched).

## Files

| File | Role |
|---|---|
| `web/tl_tokens.css` | colour, type, spacing, radius and motion tokens (`--im-*`) |
| `web/tl_im_auth.css` | sign-in screen |
| `web/tl_im_shell.css` | top bar, home, platform pages, content surfaces, phones, English left-to-right frame, overlays, page arrival |
| `web/tl_im_motion.js` | `window.TL_IM`: Web Animations helpers, per-user switch, home trend line, English text-alignment mirroring |
| `web/tl_im_page.js` | the four movements (FR-UX-84): brackets on opening, a chart's single opening; the menu marker is in `web/tl_im_side.js` |
| `web/tl_open.js` | the unified opening of a platform (FR-UX-82) |
| `web/tl_opsmap.js` | the operations room's map scene (FR-UX-83) |
| `web/tl_im_nav.js` | `window.TL_IM_NAV`: the six-section menu, analyses row and cut switch |

The platform's own `window.TL_MOTION` (`web/tl_motion.js`) is separate and unchanged.

## Coverage

| Area | State |
|---|---|
| Sign-in | done (Arabic and English) |
| Home (stage, real trend, platform index, tiles) | done, desktop and phone |
| Platform page frame (header, KPI row, tools, tabs, side menu) | done, desktop and phone |
| Transactions, Facilitation, Media Monitoring content surfaces | done |
| English | reads left to right with the design on (FR-UX-26) |
| Menus, tips, reminder, page arrival | done (FR-UX-27) |
| Interactive maps (full-screen 3D stage) | left as is until moved to the one map engine (ADR-0016); the governorate map of Transactions moved first (CR-2026-264) |
| Admin pages | not restyled; not reviewed by screenshot (the page holds a password field) |
| Payments and Real Estate Tax (reta) platforms | not reviewed: no access from the test account; reta is not to be reopened |

## One menu shape (FR-UX-28)

With the design on, Transactions and Facilitation share six sections in the same order. `web/tl_im_nav.js` holds the map; every entry clicks the platform's own tab, so links, favourites, stories and per-screen permissions are untouched, and a tab the map does not know lands under Analyses.

| Section | Transactions | Facilitation |
|---|---|---|
| Overview | leadership view, executive summary, analytical reading | leadership view, analytical reading, both systems |
| Trend over time | week, month, compare two periods (one switch) | week, month, compare two periods (one switch) |
| Map | governorates and offices, interactive, offices map (one switch) | interactive map (tab «خريطة المأموريات») |
| Analyses | channels, foreigners, inspection referral reasons, new features | user journey, processing speed, activities (summary, in depth, search), taxpayer profile, EGP 20 M limit, risk indicators, revenue basis, e-invoice registrations |
| Forecast and what-if | what-if simulation | review load and forecast, what-if |
| Reports and data | story of the week, detail table (when visible) | registration number lookup |

The same menu is not yet applied to users on the other designs, nor to the reta and Payments platforms.

### Parity between the two platforms

| Analysis | Transactions | Facilitation | Note |
|---|---|---|---|
| Analytical reading (alerts, key messages) | yes | yes, since CR-2026-219 (FR-SIMP-06) | Facilitation alerts cover application counts only: decisions of the latest week are incomplete |
| Interactive 3D map | yes | yes | same module (`tl_imap.js`, `imap3d.js`) |
| Processing speed, taxpayer profile, risk indicators | no | yes | not derivable for Transactions: its source is a daily totals sheet (counts and amounts per day), with no per-step durations or taxpayer attributes |
| Foreigners, inspection referral reasons | yes | no | specific to Transactions sources |

## Technology decisions

| Option | Decision | Reason |
|---|---|---|
| CSS custom properties (tokens) | adopted | no build change, works offline in the single file |
| Web Animations API, CSS animations | adopted | native, no dependency |
| View Transition API | available in `TL_IM.view`, progressive | not required by any screen yet |
| D3, Chart.js 4.4.1, Three.js r128 | kept | existing, pinned |
| GSAP | approved by the owner, not added | native motion covers every screen so far; add it pinned and embedded, and list it in `integrations/integrations.md`, with the first screen that needs it |
| React, Next, R3F, Motion | rejected | break the single-file offline bundle (ADR-0003) |
| MapLibre GL JS | adopted without tiles (ADR-0016, CR-2026-264) | one map engine, blank style, own geometry, no external service |
| Deck.gl | rejected | size; arcs and columns are covered by the engine |
| ECharts, TanStack | deferred | size (about 1 MB) against 134 existing charts |

## Verification

Checked on the live platform with real data, admin session, design on: home, Transactions, Facilitation and Media Monitoring at 1366x768 and 390x844, Arabic and English; no clipped figure, no sideways scroll. Checked locally with a test build: an assigned user and an unassigned user (the unassigned user's screens are unchanged), reduced motion.

Not checked: an assigned non-admin user on the live platform, the admin option by clicking, a screen reader, a physical phone, the Payments and reta platforms.
