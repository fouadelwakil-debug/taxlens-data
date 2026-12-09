# Functional Requirements

> Generated from `tools/requirements.py`. Edit there, then run `python3 tools/check_docs.py --generate`.

Priority: all listed requirements are **implemented** in build `202612092030`.


## Portal

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-PORT-01** | The portal shall load the latest app version, re-downloading the app only when version.json changes, and fall back to the cached copy when offline. | Open twice; the second open makes no app download |
| **FR-PORT-02** | The portal shall load app.html or app-v2.html according to the user's interface version (tl_ui). | Switch UI in admin; reload |
| **FR-PORT-03** | The system shall be installable as a PWA (RTL, standalone) and keep the start page available offline. | Install on Android/desktop; airplane mode |

## Access

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-AUTH-01** | Users shall sign in with username and password; the password shall decrypt the user's bundle locally and no credential is sent to any server. | Wrong password shows error; network tab shows no credential |
| **FR-AUTH-02** | After sign-in a user shall see only the platforms whose keys are in their bundle; with one platform they go straight to it. | Sign in as single-platform user |
| **FR-AUTH-03** | While signed in, access shall be re-checked every 2 minutes and on tab focus; if the user's access changed the session ends. | Disable a signed-in user; they are signed out within 2 min |
| **FR-AUTH-04** | The session shall end after 30 idle minutes and sign-out shall ask for confirmation. | Leave idle 30 min |
| **FR-AUTH-05** | Remember-me shall keep the password encrypted with a non-extractable browser key and clear it on sign-out, wrong/changed password or admin change. | Inspect IndexedDB; change password |
| **FR-AUTH-06** | A user shall be able to request a password change; the request is encrypted with the admin public key and applied when an admin opens user management. | Request change; admin opens users; new password works |

## Admin

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-ADM-01** | Admins shall create, edit, disable and remove users and set group, platforms, screens and features per user. | Create user; sign in as them |
| **FR-ADM-02** | Publishing shall fetch the latest published vault first, merge only the admin's changes, publish to GitHub and verify by re-reading. | Two admins edit different users; both changes kept |
| **FR-ADM-03** | Admins with grant_force shall force every client onto the latest app version. | Set force; clients reload |
| **FR-ADM-04** | Admins shall choose the interface version (v1, v2, clean) per user or for everyone. | Set uiAll=v2 |
| **FR-ADM-05** | A leadership summary shall be e-mailed once a week, on the first opening by the manager's account after the scheduled time. | Open as manager after schedule |

## Notifications

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-NOT-01** | Admins shall publish notices (data update / message) per platform or to all; users see them in a bell; dismissals persist across sessions. | Publish notice; dismiss; sign in again |

## Data update

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-DATA-01** | The data update centre shall read source files from a local folder on the admin device, or from files the admin drops or picks on any trusted device, aggregate them in the browser, encrypt and publish; source files are never uploaded (only the Facilitation history of ADR-0015 is kept, encrypted with an admin-only key). | Run update; inspect network: only encrypted payloads |
| **FR-DATA-02** | Disposals (tsrf) shall be updated from the Daily Data sheet of tasrofat.xlsx. | Upload sheet; weekly totals match source |
| **FR-DATA-03** | Disposals appointment bookings shall be processed in the browser into aggregated counts only, without booking or transaction numbers. | Process file; output has counts only |
| **FR-DATA-04** | Simplified-regime (simp) data shall be computed with the same logic as simp_prep.py and simp_xl.py; registration numbers are used only to de-duplicate and are not written to outputs. | Compare totals with Python output |
| **FR-DATA-11** | The data update centre shall offer «ملفات من أي جهاز»: drop or pick files or a folder on any browser, recognise each file and show what was recognised or needs a type, run the same processing, download the weekly Facilitation report instead of writing it to a folder, and keep the Facilitation history on the platform encrypted with an admin-only key so the next update can come from any device (ADR-0005 amendment, ADR-0015, CR-2026-202). | On a second computer: drop the week's files, check the recognised list, publish; figures match a folder update; simph/state.json updated |
| **FR-DATA-05** | RETA data shall be read from RETA performance reports (pptx) with the same logic as reta_update.js. | Load report; figures match slides |
| **FR-DATA-06** | Payroll data shall be read from the weekly 'system operation statistics' PDF with the same logic as run2.py/build.py. | Load PDF; figures match |
| **FR-DATA-07** | New data published while a user has TAX Lens open shall be decrypted and redrawn in place. | Publish while signed in |

## Disposals

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-TSRF-01** | The disposals platform shall provide: leadership view, executive summary, weekly and monthly analysis, registration channels, map & offices, foreigners, interactive maps, period comparison, audit-referral reasons, new jobs (appointments), offices map, weekly story, what-if simulation, analytical reading, debt & instalments, detailed table. | Each tab renders with data |
| **FR-TSRF-02** | Weekly totals shall sum daily figures per week starting Sunday. | Sum check against daily.csv |

## RETA

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-RETA-01** | The RETA platform shall show accounts, declarations, units and collection by governorate, saved reports and action plan, user journey and weekly story. | Open RETA; all sections render |
| **FR-RETA-02** | The 'new version' view shall compare each day after launch only with the same weekday in previous weeks, using actual figures only. | Compare one day manually |

## Simplified regime

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-SIMP-01** | The simp platform shall show registration forms by status (approved, auto-approved, submitted, rejected), speed of processing, activities and offices, as aggregated counts only. | Totals equal simpr/index.json st counts |
| **FR-SIMP-02** | Authorised users shall look up one registration number through the encrypted blind index and view its story. | Look up a known number |
| **FR-SIMP-03** | Weekly reports (last 12, plus > EGP 20 M subset) shall be downloadable as encrypted-at-rest Excel files. | Download a week; opens in Excel |
| **FR-SIMP-04** | On the Activities tab, users with the simp key shall pick one or more activities by code or name and see taxpayers in SAP, Excel and both; they may export the matching taxpayers to Excel. Data comes from the encrypted simpx shards and is computed on the device; nothing new is published. Admin can hide the export with feature simp_actx. | Pick 2 activities; counts match; export opens in Excel |
| **FR-SIMP-05** | The lookup shall show whether the taxpayer is registered on the e-invoice/e-receipt portal, and a tab shall analyse simp taxpayers by portal registration and export the ones to follow up. The portal sheet is read on the admin device; only simp taxpayers are published, encrypted with the simp key (ADR-0012). | Upload sheet; lookup shows status; tab totals add up |
| **FR-SIMP-06** | The simp platform shall offer an analytical reading screen with this week's alerts and three key messages. Alerts use the same rule as the Transactions platform: the latest week against the average of the four weeks before it, raised when the difference exceeds 15%. Alerts cover application counts only (SAP and Excel): acceptance and rejection are counted by submission week and the latest week is not fully decided, so they are left out and the screen says so with the number still under review. Every figure comes from the published simp aggregates; no new figure is introduced. | Open Facilitation > Analytical reading: the alerts card lists SAP and Excel applications when the latest week differs from the four-week average by more than 15% (or says there are none), shows how many of the week's applications are still under review, and the three messages match the totals on the leadership view. |

## Real estate disposals

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-TSRF-SIM-02** | The what-if page shall simulate running the disposals system in more governorates: the user picks governorates and either a % of the pilot per-capita rate or a rate per 1,000 residents, and sees expected weekly and cumulative disposals and tax using the pilot launch curve and CAPMAS population. The Egypt tax map shall colour disposals by the seller office governorate (pilot governorates only) and show units sold elsewhere as out-of-scope grey with flow lines. | Pick 2 governorates at 60%; totals match per-governorate rows |

## Payroll

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-PAY-01** | The payroll platform shall show obligation, registration, submission, regions, offices and forms, and stays hidden to all but the super-admin until released. | Non-super user cannot see card |

## Monitoring

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-MON-01** | Users granted grant_mon_<platform> shall see media and social monitoring for that platform (read only) from Supabase. | Grant monitoring; tab appears |
| **FR-MON-02** | Monitoring analysis shall provide early warning, sentiment and intent, narratives, rumours, sources, event impact and geography. | Open analysis tab |
| **FR-MON-03** | Monitoring tools shall include reply follow-up, suggested reply, saved views, daily summary, weekly report and topic comparison, plus a video room. | Use each tool |
| **FR-MON-04** | Authorised users shall trigger a monitoring run and receive comments through the ingest function. | Trigger run; counter progresses |
| **FR-MON-05** | Admins shall add, pause and delete custom monitoring topics (name, include and exclude keywords, viewers: admins or everyone with monitoring). Each active topic gets its own tab and is searched by the automatic run on YouTube and Google News using the same rule-based classification; delete removes its items. | Add topic; tab appears; run counter lists the topic; pause hides tab |
| **FR-MON-06** | Users with monitoring access shall be able to play a monitoring story: a narrated slideshow of the last 7 days (volume vs previous week, mood, topics, top issues, sources, official-page comments, early-warning alerts, response status) built from aggregates only, with no personal names. | Open monitoring; click «حكاية الرصد»; scenes play with figures matching the monitoring tabs; no names shown. |

## Collaboration

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-CHAT-01** | Signed-in users shall use channels, direct messages, announcements, requests and tasks, share a figure or chart from the current page and get a weekly summary. | Send message between two users |

## Reporting

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-REP-01** | Users with report permission shall generate the RETA performance report (19 slides) and the disposals weekly operating report (11 slides) from live data, preview them, and download as PowerPoint or PDF. | Generate; compare with original deck layout |
| **FR-REP-02** | Every table on the platforms shall be exportable to Excel. | Export a table |

## Analytics

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-AN-01** | Users shall ask questions about their platform's data in text or voice; answers are computed locally per platform. | Ask a supported question |
| **FR-AN-02** | Ten analysis models shall be computed locally per platform and enabled from the admin screen. | Enable a model; output shown |
| **FR-AN-03** | The home screen shall show data freshness, a leadership summary and alerts. | Stale data produces an alert |

## Experience

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-UX-01** | The system shall offer a daily morning brief, a personal board of pinned questions, deep links (#p=<platform>), an onboarding tour and adjustable font size. | Use each |
| **FR-UX-02** | Every page shall have an Arabic/English switch. | Switch to English |
| **FR-UX-16** | In English every interface text, tooltip, placeholder, notice, chart label, admin screen and story-player control shall be in English with consistent terms (Real Estate Transactions, Tax Facilitation, Payroll, tax office, taxpayer); activity names shall use ISIC titles and tax-office and place names shall be translated or transliterated; switching language shall keep the current screen and restore Arabic fully when switching back; the page language (lang) shall follow the choice from the sign-in screen. Taxpayer and user names stay as entered. | Switch to English on every screen and check no Arabic interface text remains; switch back to Arabic on the same screen |
| **FR-UX-03** | The v2 interface shall provide a unified top bar, side navigation and a Ctrl+K command bar. | Press Ctrl+K |
| **FR-UX-04** | Every metric shall have contextual help (ⓘ). | Hover ⓘ |
| **FR-UX-05** | No chart shall render empty on any platform. | Load platform with missing series |

## Story

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-STORY-01** | Each platform shall have a narrated weekly story computed from the latest data, ending with the 'Egypt lights up' map scene, with an optional personal spoken welcome. | Play story |
| **FR-STORY-02** | Admins shall generate story narration with ElevenLabs and publish it encrypted per scene with the key of the platform whose figures the scene speaks (both keys for a scene with two platforms), so a user hears only figures whose key they hold (ADR-0014, CR-2026-191). | Generate voice; play as user |
| **FR-STORY-03** | Spoken story numbers shall be rounded to the largest whole unit, prefixed with «حوالي» and written in Egyptian colloquial words; the media-monitoring story shall have recorded narration. | Play story; check TL_STORY_TEXTS |
| **FR-STORY-04** | The Facilitation and Disposals stories (and the leadership story built from them) shall open with the reporting period from launch to the video date, show the Egyptian Tax Authority and eTax logos on every scene, state the operating mode (Disposals pilot for Cairo, Giza, Qalyubia and Alexandria sellers; Facilitation nationwide), focus Facilitation on activities, and exclude system names (SAP/Excel) and negative figures (rejections, declines, the 20M limit). | Play story as rasha; check TL_STORY_TEXTS |
| **FR-STORY-05** | The Disposals, Facilitation and leadership stories shall be available in Arabic, English and French, chosen on the story start screen; governorate names and ISIC Rev.4 activity titles (UN, English/French) are translated, and narration is recorded per language in separate encrypted packs (story/<platform>-<lang>.json). | Play story in EN/FR as rasha; check audio packs |
| **FR-STORY-06** | The Transactions and Facilitation stories shall open with a weekly 'new this week' scene, show registration channels (mobile/web share and weekly stacked trend) and animated races (governorates by transactions, activities by applications), all drawn on-device from published aggregates. | Play tsrf and simp stories in AR/EN; check news, chn, race scenes |
| **FR-STORY-07** | From a top-bar «استديو الحكايات» tab, the admin shall choose story, language, edition and size, preview, and export the Transactions, Facilitation and leadership stories as MP4 videos rendered in the background on the admin device (no screen-capture prompt, no extra windows, several videos queued, each with a progress bar, file named platform - language - date); videos are kept on that device and can be downloaded or shared through the device share sheet (e.g. WhatsApp), in Arabic, English or French, 16:9 or 9:16, as an internal edition or an external edition without money figures; files are saved locally, sending is manual, each export is logged, and the admin is reminded when no video was made for 7 days (ADR-0013, RISK-15). | Open the tab, queue tsrf ar and simp ar; both render in the background with progress and download as «platform - language - date».mp4 with sound; share a «للواتساب» file; check log entry and absence of money figures in ext |
| **FR-STORY-08** | «استديو الحكايات» shall offer a presentation film («فيلم العروض», The New Nilometer) for international events: one continuous cinematic sequence drawn on a single canvas (Nilometer opening, the Nile as a river of data, Egypt lighting up by governorate with light columns, «النبض» big figures, «الإنسان» one citizen's four-step journey, and a finale pulse with the ETA and eTax marks), narrated in Arabic, English or French and built from the published aggregate Transactions figures (transactions, collections, governorates by unit location, registrations, mobile share, journey funnel), with the money figures shown; Tax Facilitation figures appear on screen only for a viewer who holds that platform's key and are never spoken in the narration, which is encrypted with the Transactions key; it is previewed and downloaded like the other stories (CR-2026-177 pilot, CR-2026-180 full cut). | Open «استديو الحكايات», choose «فيلم العروض» in English; preview runs as one continuous take; download renders an MP4 with the figures and narration |
| **FR-STORY-09** | The leadership story shall play as one continuous cinematic take: a single backdrop behind all its scenes (night sky, Egypt map with the Nile lit, a camera that changes angle per chapter, gold dust and light rays, a light sweep at each chapter, light converging into a pulse at the close). The backdrop carries no figures, fades its map out under scenes that draw their own map, and leaves the scenes, narration, editions and platform keys unchanged; its number scenes (big figures, percentages, the counter, KPI cards, the citizen journey, the two spheres and the speed clock) are drawn cinematically on that backdrop from the scene's own built fields only, so editions keep their figures (CR-2026-182, phase 2); the charts (weekly columns, ranking, flow, weekly news, milestones, text and forecast) follow the same rule (CR-2026-185, phase 3), as do the governorate and activity races, registration channels and the daily pulse (CR-2026-187, phase 4); its map scenes take the same gold palette while colours that carry meaning stay unchanged (CR-2026-190, phase 5); the backdrop stays still behind data scenes (CR-2026-184) (CR-2026-181, phase 1). | Play the leadership story; the backdrop moves continuously and changes angle at each chapter |
| **FR-STORY-10** | «استديو الحكايات» shall be a menu (stories, downloads, library) with language, edition and purpose as compact choices; it shall be available to the admin and to groups the admin enables (off by default), show each user only the stories their keys open, limit groups without internal permission to the external edition, let the user untick scenes before downloading (intro, outro and closing logo fixed) with a short preset, a live length and size estimate and play-from-scene, show the data date and whether narration is ready for the chosen language, and warn before rendering on browsers that cannot render (ADR-0013 amendment, CR-2026-191). | As a user in an enabled group: open the studio, untick scenes, download; only the external edition is offered without internal permission |

## Geography

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-GEO-02** | The interactive maps shall offer a true-3D view (WebGL) next to the current view, chosen once and remembered per device. The 3D view uses the same governorate boundaries, metric, timeline, forecast, what-if, selection, comparison and analysis colours; shapes built on special layers (dots, arcs, offices, foreign, heat, swipe, two-metric, twin) stay 2D with a notice. | Toggle 3D; change metric and mode; select a governorate; dots mode falls back to 2D |
| **FR-GEO-03** | The interactive maps shall offer a narrated minister tour that flies over the five largest governorates with spoken Egyptian-colloquial captions. | Press the tour button on any map |
| **FR-GEO-04** | Clicking a governorate shall fly to it and open a card with its rank, weekly trend, goal status and its tax offices, each office expandable for details. | Click a governorate; click an office |
| **FR-GEO-05** | The goal mode shall colour governorates green/amber/red by expected goal attainment and show each governorate's expected date to reach its goal. | Open goal mode; hover a governorate |
| **FR-GEO-06** | Playing the timeline shall show short captions at milestones: round totals crossed, a new leading governorate, and a record period. | Press play on the timeline |
| **FR-GEO-07** | The Egypt tax map shall colour governorates by any system the user can see, by count, per 1,000 residents (CAPMAS population) or an engagement index (100 = national average), with top and bottom rankings. | Home → 🗺 خريطة مصر الضريبية; click a system card; switch the measure |
| **FR-GEO-08** | Admins shall set a national goal per system; each governorate is shown as % of its population-share goal. Goals are stored in vault.goals, encrypted with each platform key. | Admin: 🎯 الأهداف on the Egypt tax map; switch to الهدف |
| **FR-GEO-09** | The Egypt tax map shall offer a narrated minister tour across all systems the user can see (approved voice when recorded with the leadership story) and a timelapse film from the first saved report. | Egypt tax map: 🎙 جولة الوزير / ▶ فيلم الانتشار |
| **FR-GEO-10** | A unified operations room shall show the Egypt tax map full screen, cycling through the systems every 12 seconds with a clock and a ticker of headline figures; the morning brief shall add the top and bottom governorates from the map with a button that opens it. | Home → 🖥 غرفة العمليات; first sign-in of the day |
| **FR-GEO-11** | The Egypt tax map shall show tax offices at their published coordinates, sized by disposals handled, matched by name within the same governorate only, and state how many offices lack published coordinates. | Egypt tax map: 📍 المأموريات |
| **FR-GEO-12** | The Egypt tax map shall be light by default (dark optional; dark in the operations room), hide systems the user has no key for, and offer: the missed opportunity if every governorate reached the national per-capita average, a full governorate card across systems, weekly risers and fallers with arrows, a 6-region grouping, a side-by-side comparison of two systems, and a PNG export. | Egypt tax map: click a system, a governorate; 🗺 الأقاليم, ⚖ مقارنة, ⬇ صورة |

## UX

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-UX-10** | The interactive map shall warn when its data is older than the platform data (date of each and the gap in days), and every headline metric in every platform and in the unified header shall carry an (i) definition. | Open a platform map with stale map data; hover the (i) on a KPI |
| **FR-UX-11** | Every platform shall show the same sections (overview, map, analysis, forecast and what-if, reports and data), each listing only its own original tabs; a data-status page shall list each source, its last date, age and status; answers in Ask that name a governorate shall offer to open it on the Egypt tax map. | Open any platform; Home → 📋 حالة البيانات; Ask about a governorate |
| **FR-UX-12** | With ?lens (preview) the home page shall open on an executive view titled «الموقف الحالي»: data freshness, a period switch (last week / 4 / 12 weeks / since launch) whose choice is kept across screens, KPIs with period, unit and comparison basis (or an explicit note when a metric has no period), one main weekly chart with its last-update date, provable changes (every headline figure, change and chart names the platform it comes from), and one summary card per platform in the user's bundle (freshness, main figure with comparison, a small trend visual, secondary figures, top alert, and buttons to enter the platform, open its story and, for tsrf, explore). Any tsrf KPI, change or chart bar shall open an explore view (metric, period, week and governorate filters shown as removable chips, sortable table, CSV export, reset, Esc/back) that distinguishes zero, no data, partial governorate data (<70% of the system figure) and load errors; motion is tied to meaning (the clicked card morphs into the page it opens and back, digits roll when the period changes, the period band slides on charts, card visuals draw once when first seen, the main chart grows once per session), never runs in the background, stops under reduced motion, and all controls work by keyboard. | Open the app with ?lens; change the period; click a KPI; pick a week and a governorate; sort, export, press Esc |
| **FR-UX-13** | With ?lens (preview) Real-Estate Disposals, Tax Facilitation and Payroll shall share one navigation of six sections (نظرة عامة، الاتجاه، الخريطة، التوزيع، المتابعة والمخاطر، التوقع والبيانات) with view chips; every original tab stays reachable as a view (unmapped tabs fall under التوزيع; detail tabs merged into a unified view sit under «التفاصيل الكاملة»), the platform header uses the home page's navy style, the last view per platform is remembered, and the alerts count shows on المتابعة والمخاطر. All three shall offer the same unified views where data allows: الاتجاه (daily/weekly/monthly or per report, comparison with the previous period, sortable table, CSV), التنبيهات with data freshness; plus a user funnel and a 4-week forecast for tsrf and a regions map for payroll (regions grouped by governorate, uncovered governorates grey, not zero). | Open the app with ?lens; enter each platform; open every section and view chip; switch trend granularity and metric; export CSV |
| **FR-UX-14** | With ?lens (preview) the interface shall: show one notification at a time in a corner queue that shrinks after 10 s; group secondary top-bar buttons under «المزيد» and add «وضع العرض» (full-screen presentation of the current position then each permitted platform, auto-advancing with a progress bar, arrows/Space/Esc, F key, hidden on phones); gather the floating buttons behind one button; use one line-icon set instead of emoji on buttons; give Chart.js charts the Lens font, colours, RTL tooltip and staggered drawing; offer a chart-to-table switch on Lens and platform charts; unify tables and cards with reveal-on-scroll; show a shimmer skeleton while loading; show a 4-step first-visit guide to the new platform menu; use the navy identity on the login screen; and move with a sliding section indicator, staggered chips and menus and directional page transitions. All motion stops under reduced motion and none of it changes figures, data or permissions. | Open the app with ?lens; check one toast at a time, «المزيد» menu, «وضع العرض» with arrows and Esc, the floating button, the chart/table switch, the first-visit guide, and the login screen; repeat with reduced motion |
| **FR-UX-15** | The Lens design shall be assigned per user by an administrator (user bundle field ui='lens'), either in the user form or for all members of a group at once with a confirmation step; only assigned users see Lens, they may return to the current design for the session and back, users without it see no switch, ?lens works for administrators only, ?nolens turns it off for the page, and the login screen follows the design of the last user on the device. | Assign Lens to one user and to a group from الإدارة → المجموعات; sign in as an assigned and an unassigned user; use «الشكل الحالي» and «جرّب التصميم الجديد» |
| **FR-UX-17** | The Intelligence in Motion design shall be an opt-in design assigned per user by an administrator (user bundle field ui='motion'), in the user form or for all members of a group; unassigned users keep the current design unchanged; the device remembers the last signed-in user's assignment for the sign-in screen; ?motion previews it for administrators only and ?nomotion turns it off for the page. Its identity is large type and one red signal line, drawn in CSS only (no lens artwork, no WebGL): on the sign-in screen the line runs from the platform name to the sign-in panel; it honours reduced motion and works in Arabic (RTL) and English (LTR), with fields and sign-in logic unchanged. | Assign «Intelligence in Motion» to one user from الإدارة; sign in as that user and reopen the portal: the new sign-in screen shows; sign in as an unassigned user: the current design returns |
| **FR-UX-18** | For users assigned the Intelligence in Motion design the signed-in shell shall follow it: a flat deep-navy top bar, a home stage with the platform name and the red signal line, and the platforms listed as a numbered index separated by rules instead of boxed cards, with a one-time staggered entrance per session; every card keeps its target, story button and keyboard focus; the layout shall not scroll sideways on phone, laptop or large screens; unassigned users see the home unchanged. | Sign in as an assigned user on a phone, a laptop and a large screen: the home shows the stage and the numbered index and a platform opens from it; sign in as an unassigned user: the home is unchanged |
| **FR-UX-19** | For users assigned the Intelligence in Motion design every platform page shall use its shell: a flat page header with the platform name and the red signal line, the section tabs as underlined text with a red indicator on the active one, actions as text buttons with the story button kept as the primary, and a quiet side navigation whose active item is marked by the red line; all tabs, actions and keyboard focus keep working, the page shall not scroll sideways on a phone, and unassigned users see no change. | Sign in as an assigned user and open each platform: header, tabs and side navigation follow the design and every tab opens; repeat on a phone; sign in as an unassigned user: pages are unchanged |
| **FR-UX-20** | For users assigned the Intelligence in Motion design the content surfaces of the leadership view shall follow it without moving or resizing anything: cards separated by hairlines instead of shadows, the totals counter on flat navy with the red line on top, and the narrative summary marked by the red line; figures, labels and layout are unchanged and unassigned users see no change. | Open عرض القيادة as an assigned user: cards have no shadow, the counter is flat navy and every figure shows in full; as an unassigned user the view is unchanged |
| **FR-UX-21** | For users assigned the Intelligence in Motion design the home with data shall present the platform tiles as a numbered index with their figures (rules instead of boxed cards, sparklines in the brand red) and shall draw the red line on the home stage from the real 12-week series the platform already shows in the first tile, with the same points and its title as a caption; nothing is computed or invented for it, and when that series is not available the plain line stays; figures, targets and buttons are unchanged and unassigned users see no change. | Sign in as an assigned user with data: the stage line follows the first tile's 12-week series and carries its title; tiles show every figure in full; as an unassigned user the home is unchanged |
| **FR-UX-22** | For users assigned the Intelligence in Motion design the figures in a platform header shall be shown as a ruled row instead of boxed cards, and charts shall use the design's tooltip and legend style (dark navy tooltip, point-style legend) through chart defaults only; series, scales, colours and values are untouched, and the previous defaults are restored when the design is switched off. | Open a platform as an assigned user: header figures show in full in a ruled row and chart tooltips are dark navy; switch the design off: charts return to the current style |
| **FR-UX-23** | For users assigned the Intelligence in Motion design the analysis tabs shall follow it: the period filter bar is flat with a rule under it, and tables use an ink rule under the header, tabular figures and a soft row highlight on hover; font sizes, column widths and values are unchanged and unassigned users see no change. | Open التحليل الأسبوعي and a tab with a table as an assigned user: the filter bar is flat and tables follow the design with every value in full; as an unassigned user they are unchanged |
| **FR-UX-24** | For users assigned the Intelligence in Motion design the Facilitation and Media Monitoring platforms shall use the same content surfaces as the Transactions platform: the Media Monitoring page shows one title only (its own stage, flat navy with the red line), cards with hairlines instead of shadows, flat figure tiles that keep their meaning-colour edge, the summary marked by the red line and tables with the ink header rule; sizes, positions, colours of meaning and values are unchanged and unassigned users see no change. | Open التسهيلات and الرصد as an assigned user: cards have no shadow and every figure shows in full; as an unassigned user both are unchanged |
| **FR-UX-25** | For users assigned the Intelligence in Motion design, on phones every platform page shall keep one 16px page margin for the breadcrumb, header, figures row, tabs and content; figure labels and notes shall wrap instead of being cut; and the top bar shall fit all its buttons without cutting the brand mark. | At 390px wide on the live platform with real data: no text touches the screen edge, no figure note ends with an ellipsis, no horizontal scroll, and all top-bar buttons are visible. |
| **FR-UX-26** | For users assigned the Intelligence in Motion design, English shall read left to right: every element takes the left-to-right direction, the side menu sits on the left, floating buttons and the assistant panel on the right, and text the platform pins to the right is left-aligned; Arabic stays right to left and users on the other designs are not affected. | On the live platform in English with the design on: sentences end with their full stop on the right, the side menu is on the left, labels and menu items are left-aligned and no page scrolls sideways; switching back to Arabic restores the right-to-left layout; a user without the design sees no change in either language. |
| **FR-UX-27** | For users assigned the Intelligence in Motion design, menus, tips and the studio reminder shall share one surface (hairline, 12px corners, one soft shadow), and a platform page shall arrive with one short fade and its header with a short rise, with no movement when the device asks for reduced motion. | On the live platform with the design on: opening a platform shows one short fade; the platform menu has a hairline and 12px corners; with reduced motion set the page simply appears; nothing shifts after the animation ends. |
| **FR-UX-28** | For users assigned the Intelligence in Motion design, the Transactions and Facilitation platforms shall share one menu shape: six sections in the same order (overview, trend over time, map, analyses, forecast and what-if, reports and data); a section lists its analyses, and an analysis that exists in several cuts (week, month, compare two periods; several maps) is one entry with a switch. Every entry activates the platform's own tab, so no analysis is removed and a tab hidden by permissions stays hidden. | On the live platform with the design on: the side menu of each of the two platforms shows at most six sections with the same names; Trend over time shows one switch with week, month and compare; returning to a section restores the last cut; every analysis reachable before is still reachable; a user without the design sees the previous menu. |
| **FR-UX-29** | For users assigned the Intelligence in Motion design, the home page shall use the optical composition chosen by the owner: one platform is in focus at a time, its main figure set large inside focus brackets with a measuring scale showing where the newest week sits between the lowest and highest week of its line, and the platforms shown beside it as sheets, each with the tile's own series as bars from zero (oldest to newest, the newest in red, captioned with the number of weeks) instead of an unlabeled line; pointing at or focusing a sheet brings that platform into focus. Every word, figure, line and button is read from the home tiles the platform already draws; no value is calculated, and when no tile is available the previous home is shown. | On the live platform with the design on: the figure in focus equals the first tile's main figure; pointing at another sheet changes the figure in focus to that tile's; each sheet shows the same figures as its tile; Enter and Story open the same targets; phone width stacks the sheets with no sideways scroll; English reads left to right; a user without the design sees the previous home. |
| **FR-UX-30** | For users assigned the Intelligence in Motion design, analysis screens shall use the same optical language as the home: the soft field background and sections as white sheets on the Transactions and Facilitation platforms; on the Facilitation weekly trend the latest week stands as the figure in focus, with focus brackets and a measuring scale showing where it sits between the lowest and highest week; and in tables the row the user picks is magnified by height and type size only. Every word and figure is read from the screen's own weekly table and the platform's own model; no value is calculated. | On the live platform with the design on, Facilitation > Trend over time > Week: the figure in focus equals the first row of the weekly table, the scale ends equal the lowest and highest week, clicking a row magnifies it and clicking it again restores it; sections have a top rule and no card border or shadow; a user without the design sees no change. |
| **FR-UX-31** | For users assigned the Intelligence in Motion design, the home page shall fit one screen on desktop without vertical scrolling: the stage, the weekly news with the home actions beside it, and a one-line footer with the logos; sizes follow the window height. In the footer the Ministry of Finance and the Egyptian Tax Authority marks come first and are the larger marks; the eTax mark follows them, smaller and without a white plate. On phones and on windows shorter than about 700 pixels the page scrolls. | On the live platform with the design on at 1440x900 and 1366x768: the page height equals the window height and the footer ends at the bottom edge; every home action (leadership story, tax map, data status and the rest) is visible beside the weekly news and can be clicked; a user without the design sees the previous home. |
| **FR-UX-32** | Wherever the organisation marks are shown together (sign-in band, home footer, side-menu block), the Ministry of Finance and the Egyptian Tax Authority marks shall come first and be the larger marks; the eTax mark follows them and is smaller, on a plate no taller than about 60% of the seals. | On the sign-in screen and the home footer, desktop and phone: the two seals have equal height, the eTax plate is shorter than the seals and placed after them, and nothing overflows sideways. |
| **FR-UX-33** | For users assigned the Intelligence in Motion design, the collected total on the Transactions overview shall stand as the figure in focus on the field (focus brackets, no navy block) with the same rolling digits and the same sentences under it, the Transactions content shall sit on the same soft field as the home, and Media Monitoring shall use the same optical language: title on the field, topic tabs, and content sections as sheets. No value or control is added or removed. | On the live platform with the design on: the collected total shows the same value as before inside brackets with no sideways scroll on desktop and phone; the Media Monitoring title, source chips, topic tabs, story button and pin button are all readable on the light field and work as before. |
| **FR-UX-34** | For users assigned the Intelligence in Motion design, on phones the floating buttons (ask your data, voice, chats, tools) shall stand in one column above the bottom bar without overlapping each other, leave the screen while the reader scrolls down, and return on scrolling up. The buttons and their actions are unchanged; wider screens and users without the design are not affected. | On a phone-width window with the design on: no two floating buttons overlap; after scrolling down they are hidden and content is uncovered; scrolling up shows them again; on desktop and for a user without the design positions are as before. |

## Analytics

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-AN-20** | Lens views shall not compare incomplete periods as if complete (a partial last day or month is marked and compared only with the same days or weeks of the previous period), shall show the tsrf collection rate as a 4-week moving ratio of tax paid to tax due, shall not compute payroll changes across a recorded data break and shall express them per week, shall show outstanding tax and the inspection backlog, flag the latest week when it is two or more standard deviations from the previous eight normal weeks, show goal progress when a goal exists, compare governorates by count, per 100k residents or per tax office, and shall not raise governorate drop alerts when governorate data covers under 70% of the system figure for the same weeks. | Open Lens: simp trend shows the partial last day note; tsrf monthly shows the partial month comparison; pay trend shows break notes; tsrf risk shows المستحقات |

## Geography

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-GEO-01** | The system shall provide a directory of Egyptian Tax Authority and RETA offices by governorate with search and map links, and full-screen platform maps. | Search an office |

## Events

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-LAUNCH-01** | A launch-ceremony mode shall present the Ministry of Finance branding with 3-D scene and music that work offline. | Start ceremony mode offline |

## Experience

| ID | Requirement | Acceptance check |
|---|---|---|
| **FR-UX-06** | With the 2027 design (ui=lux) every information platform shall open with the same unified header: breadcrumb, platform name, one-line summary, data freshness, four KPIs from TLX_INFO, and one toolbar in fixed order (story, ask the data, report, export, update data, platform tools). Each toolbar button triggers the platform's original control; platform-only tools live in a side sheet. | Open each platform with ui=lux; same header and order; every button opens the original feature |
| **FR-UX-07** | The 2027 design shall use one calm motion system: spring press on buttons, a one-time entrance per home card per page view (data refreshes update in place), numbers count once, sliding sheet; all motion stops when the device asks for reduced motion. | Watch entrance and press; enable Reduce Motion and reload: no animation |
| **FR-UX-08** | Admins shall assign the 2027 design per user from user management (ui=lux); other users keep their current design; ?lux previews it. | Set ui=lux for one user; only that user gets the new design |
| **FR-UX-09** | On the home cards the colour of the weekly pill (green up / red down) and its sparkline shall be computed from the same figure the pill shows: tsrf weekly collections (tax + penalties), simp weekly submissions, reta 6-day declaration increase vs the 6 days before. | tsrf +79.4 M with collections above last week shows green |
