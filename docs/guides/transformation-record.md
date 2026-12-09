# Transformation record: TAX Lens — Intelligence in Motion (Ultimate Master Prompt)

The persistent record asked for by the directive (section 36). Update it after each phase; a new session resumes from here.

Last update: 2026-12-09 · live app version 202612092330 (CR-2026-243).

## 1. Where the work stands

| Phase | State |
|---|---|
| 1 Discovery and baseline | done earlier: audit (109 JS, 13 CSS, 134 Chart.js charts, 625 colours, 1,058 `!important`), screen inventory, checkpoints `pre-im-checkpoint` and `pre-ultimate-checkpoint` (local tags in both repos) |
| 2 Creative exploration | done: three directions x three screens as working prototypes (`taxlens-src/design/exploration/`), rendered at 1440x900 with motion off |
| 3 Art direction and technology strategy | direction selected (section 3); typography and technology decisions below |
| 4 Design and experience architecture | started: home built in the selected language (`web/tl_im_home.js`); the opt-in layer from CR-2026-203 to 222 is the base |
| 5 to 10 | not started |

## 2. Honest assessment of what exists in the app

The opt-in design shipped so far (`html[data-im="1"]`) is a flat skin over the previous screen compositions. Measured against this directive it does not pass the static screen test: screens are still card grids with a new surface. What stays as foundation: per-user assignment, tokens, the six-section menu (FR-UX-28), English left-to-right (FR-UX-26), phone layout (FR-UX-25), the Facilitation analytical reading (FR-SIMP-06).

## 3. Creative direction

Three directions were built and compared on the same three screens (executive overview, weekly trend analysis, tax offices table):

| | A Architectural | B Optical | C Cinematic |
|---|---|---|---|
| Idea | paper, ink, one red; rules and a strict grid; monumental numerals; no cards | one thing in focus, the rest recedes; focus brackets, measuring scale, magnified week and row | dark full-bleed stage, data as landscape, figures as titles, readings as a lower third |
| Strongest | static quality, typography, authority, clarity, accessibility, cheapest to run | originality and the link to the name; interaction | first impression |
| Weakest | least motion by itself | overview drifts toward soft glass cards; dimmed rows cost contrast; widening a bar can be read as a larger value | dark only; dense analysis is harder to read; stacked colours go muddy |

Owner decision 2026-12-09: the home page follows **B (optical)**, not A; A read as empty and pale on the real home. CR-2026-232: analysis screens moved to the same optical language (soft field, sections as sheets) so the home and the platforms read as one design. The same change restores the home actions on wide screens: since CR-2026-223 the new home hid the header line that carries them (leadership story, tax map, data status, operations room) for users whose header holds the admin button; they now sit beside the weekly news. CR-2026-233 (FR-UX-33): the Transactions collected total became the figure in focus on the field, and Media Monitoring moved to the same language (title on the field, sections as sheets). CR-2026-234 (FR-UX-34): on phones the floating buttons stand in one column and leave with the bottom bar while scrolling down (web/tl_im_fabs.js). For users without the design the same overlap was fixed in CR-2026-238 (FR-UX-36), column only, no hiding.

Initial selection by the reviewer: **A as the foundation, with B's optical behaviours as the interaction layer, and C reserved for two moments** (application launch and sign-in, and the story/presentation stage).

Five signatures of the unified language:

1. The monumental figure standing on a rule, with a frieze of the real weekly bars under it.
2. The red line as the focal axis: it marks the item or level in focus and nothing else is red.
3. Focus brackets that travel to whatever is in focus (week, row, figure).
4. The measuring scale under a key figure: where the current value sits between the lowest and highest of the period.
5. Numbered sections and readings (01, 02, 03) instead of cards.

Rules carried from the review: magnify by height and type size, never by bar width; items out of focus keep at least AA contrast; no drawn lens (rejected by the owner earlier); Arabic is composed first, English mirrors it.

## 4. Typography

Cairo (existing, approved) for all Arabic and interface text, weights 600 to 800, with 200 to 300 never used for body text. IBM Plex Sans 300/500 for large and tabular numerals is a candidate from directions B and C; adopting it in the app means one more embedded font (SIL OFL, about 70 KB for three weights) and an entry in `integrations/integrations.md`. Decision pending the first screens.

## 5. Technology decisions

Unchanged from `guides/intelligence-in-motion.md`: CSS tokens, Web Animations API, CSS animations, View Transition API (used in the prototypes for shared-element navigation), D3 and Chart.js kept, Three.js r128 kept for the existing 3D map only. GSAP approved by the owner and still not needed. React, MapLibre, Deck.gl rejected (single-file offline bundle, external tiles). ECharts and TanStack deferred (size).

## 6. Screen inventory and state

| Screen | Selected direction applied | Verified live |
|---|---|---|
| Sign-in | no | — |
| Home | yes, CR-2026-226 (FR-UX-29): optical composition (figure in focus with brackets and measuring scale, platforms as sheets). The architectural version of CR-2026-223 was rejected by the owner as empty and pale. CR-2026-228: the owner found the unlabeled lines on the sheets meaningless, so each sheet shows its last weeks as captioned bars from zero with the newest week in red. CR-2026-229 (FR-UX-31): at the owner's request the home fits one screen on desktop, with the news and actions in one band and a one-line footer. CR-2026-230: owner's rule for the footer marks, ministry and authority first and larger, eTax after them, smaller and without a plate. CR-2026-231 (FR-UX-32) applies the same rule at the source for every user: sign-in band, base home footer and the side-menu block | pending |
| Transactions (15 tabs) | partly, CR-2026-224: ruled sections instead of cards; tables magnify the picked row; the collected-total counter is still the previous block | pending |
| Facilitation (20 tabs) | partly, CR-2026-224 (FR-UX-30): ruled sections on every tab; weekly trend has the figure in focus, brackets and scale; tables magnify the picked row | pending |
| Media Monitoring | no | — |
| Interactive 3D map | no (kept as is) | — |
| Admin | no | cannot be screenshotted (password field) |
| reta, Payments | no | no access from the test account |

## 7. Next steps

1. Verify the new home on the live platform with real data.
2. Build the selected language on the next two real screens inside the opt-in design: Facilitation trend and the tax offices table.
3. Static screen test and jury review on those three, then roll out screen by screen and fill section 6.

## 8. Known limits

- The prototypes use representative figures, not platform data.
- Prototype review so far is desktop 1440x900; phone and English compositions of the new language are not designed yet.
- No performance or accessibility measurement has been run on the new language.

## Measurements, 2026-12-09 (CR-2026-236)

Measured on the built app with stand-in tiles (local, Chromium):

- Contrast on the home: 17 text and background pairs on desktop, 16 on phone, all pass WCAG AA. Lowest: weekly change in green on the field, 4.59 (large bold text, needs 3); sheet number in red on a resting sheet, 4.67 (needs 4.5).
- Contrast on analysis screens after the field background: two findings, both fixed in this change. Small red labels on the field measured 4.3 and now use the darker red (#B3261E, 5.5); the breadcrumb separator measured 3.09 and was darkened.
- Keyboard: the home sheets were links with buttons inside them and a label that hid their figures from assistive technology. They are now named groups; their own buttons are the keyboard path. Focusing a sheet button brings that platform into focus; Enter opens it.
- Touch targets on phones: sheet buttons measured 34 pixels high; now 46.
- Idle cost on the home over 10 seconds: 300 ms of task time with the design on, 283 ms with it off (script 169 against 158 ms).

Live scan with real data (admin, 1440x900, CR-2026-236 build): home 20 pairs, Media Monitoring header 9 pairs, all pass; Facilitation 23 pairs and Transactions 27 pairs, with three findings fixed in CR-2026-237: the current-page name in the breadcrumb (3.09), its separator (4.34) and the thousands separators of the collected total (2.61 against the 3 needed for large text).

Not measured: a real screen reader, a physical phone, load time on the live host.

## Scorecard, end of 2026-12-09

Status of each screen in the opt-in design, and how far it has been checked. "Live" means on the published platform with real data, signed in as the admin; "local" means the built app with stand-in data.

| Screen | Language | Desktop | Phone width | English | Not checked |
|---|---|---|---|---|---|
| Home | Optical (owner's choice), one screen | live | live | live (earlier build), local | physical phone, non-admin user live |
| Transactions | Optical: field, sheets, collected total in focus | live | live (collected total) | live | other tabs on phone |
| Facilitation | Optical: field, sheets, weekly lead | live | local | earlier build | weekly lead on phone live |
| Media Monitoring | Optical: title on the field, sheets | live | live (header) | live | inner tabs beyond the first |
| Sign-in | Navy stage with the red line (launch language), marks by the owner's rule | local | local | not checked | live after CR-2026-231 |
| Admin | Previous look | not checked | not checked | not checked | screenshots of this screen are masked for the reviewer |
| reta, Payments | Untouched by decision / no access | not checked | not checked | not checked | all |

Open decisions that belong to the owner: trying the design as a normal user; generalising the unified menu beyond the design; whether IBM Plex Sans is embedded for numerals (Cairo is used today).

Honest limits: the charts inside the platforms keep their previous styling; the phone bottom bar on the home lists Transactions tabs (existing behaviour, not changed); no screen reader or physical device was used.

## Menu blanking, found by the owner (CR-2026-239)

The owner reported the menu "lighting up and going off" while in use. Recorded on the live platform: after every section click the side menu had no sections for about 250 to 300 ms. Cause: the platform rebuilds its side menu from scratch when the open tab changes, and the six sections were put back only on the next 400 ms timer turn. Fix: the side menu is observed and the sections are restored in the same turn, before paint; the section buttons and the marker are kept as the same elements across redraws. Motion added at the owner's request: sliding marker, sliding thumbs on the in-page switches, ordered arrival of sections, rise of the opened screen (FR-UX-37). Local recording after the fix: 0 blank frames in about 560 frames across three clicks.

Live recording after CR-2026-239 (admin, 1440x900, six section clicks, 835 frames): no frame without the six sections; the marker passed through 74 positions. The live check also showed the focus returning to the wrong section when the page itself did not have the window focus; CR-2026-240 records the activated section at the click as well.

## Sweep of every Transactions tab, live (CR-2026-241)

All fifteen Transactions tabs were opened on the live platform (admin, 1440x900) and scanned for leftover dark blocks and for text below AA contrast.

- Executive summary: its header was still a navy block. Restyled in CR-2026-241 (text on the field, red start line). Checked locally with the live markup; not yet seen live.
- What-if: the percentages measured 4.5 against 4.5 needed; darkened.
- Interactive map: the dark stage is the map's own night theme and is left as it is.
- Appointments: the heat cells put white figures on mid blues (2.5 to 4.2). This comes from the platform's own heat scale, exists without the design too, and is not changed here; it needs a decision on the scale itself.
- The remaining tabs had no finding.

Completed after the connection returned (live, admin, 1440x900):

- Executive summary header: seen live in the new language.
- Facilitation: all twenty tabs opened and scanned, no dark block and no text below AA.
- Media Monitoring, five inner tabs: white labels on the negative red measured 3.9 (negative flag, report button); the negative colour is the darker red in CR-2026-242. The video room keeps its dark stage (its own theme). Left for a decision on the scales themselves, as with Appointments: the sentiment heat cells in Analysis (white on green, orange and red, 2.3 to 3.8). Not changed: source avatars use each source's own colour (one green measures 3.4), and some grey meta text in Facebook engagement measures 2.6 on white; both come from the platform's base styles.

CR-2026-242 seen live: the negative flag in Media Monitoring measures 5.68. Heat scales (CR-2026-243), applied inside the design after the owner said to continue: a white veil over each cell's own colour and dark figures. Previewed on the live platform with real data before release: 131 Appointments cells, lowest contrast 7.83; 15 Monitoring heat labels, lowest 8.21 (before: 2.3 to 4.2).

## Phone-width sweep, live (2026-12-09, build 202612092330)

Every tab was opened at a 390 pixel window on the live platform (admin) and checked for content leaving the screen sideways: Transactions 15 tabs, Facilitation 20 tabs, Media Monitoring 5 inner tabs. No finding. The Monitoring topic tabs stay on one line (41 pixels high each). A first pass over Facilitation that waited only one second per tab reported cards 28 pixels off; it did not reproduce when each tab was given two seconds or when two of those tabs were followed step by step, so it is recorded as an artefact of the fast pass, not as a defect. Heat cells after CR-2026-243 were re-measured live on Appointments: 131 cells, lowest contrast 7.83.

Still not checked by anyone: a physical phone, a screen reader, a normal (non-admin) user on the live platform, the sign-in screen live after CR-2026-231.
