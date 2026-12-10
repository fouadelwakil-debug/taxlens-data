# Traceability Matrix

> Generated from `tools/requirements.py`. **Code anchor** is an exact string that must exist in `app.html` (or in the portal `index.html` when prefixed `index.html:`). `check_docs.py` fails if an anchor disappears, which means the code changed and this requirement must be reviewed.

| Requirement | Area | Code anchor | Verification | NFR / ADR / RISK |
|---|---|---|---|---|
| FR-PORT-01 | Portal | `index.html:cache-first: re-download` | Open twice; the second open makes no app download | NFR-PERF-01, NFR-AVL-02, ADR-0004 |
| FR-PORT-02 | Portal | `index.html:tl_ui` | Switch UI in admin; reload | NFR-PERF-01, NFR-AVL-02, ADR-0004 |
| FR-PORT-03 | Portal | `index.html:manifest.webmanifest` | Install on Android/desktop; airplane mode | NFR-PERF-01, NFR-AVL-02, ADR-0004 |
| FR-AUTH-01 | Access | `TL_UNLOCK=function` | Wrong password shows error; network tab shows no credential | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-AUTH-02 | Access | `TAX Lens shell: sign-in, platform registry` | Sign in as single-platform user | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-AUTH-03 | Access | `re-check every 2 minutes` | Disable a signed-in user; they are signed out within 2 min | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-AUTH-04 | Access | `automatic sign-out after 30 idle minutes` | Leave idle 30 min | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-AUTH-05 | Access | `Remember me: the password is kept encrypted` | Inspect IndexedDB; change password | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-AUTH-06 | Access | `Change my password: the request is encrypted` | Request change; admin opens users; new password works | NFR-SEC-01..05, ADR-0002, RISK-02 |
| FR-ADM-01 | Admin | `user management inside the shared file` | Create user; sign in as them | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-02 | Admin | `دمج: اللي غيّرته انت بيتطبق` | Two admins edit different users; both changes kept | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-03 | Admin | `admin force-update` | Set force; clients reload | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-04 | Admin | `Interface version switch` | Set uiAll=v2 | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-05 | Admin | `التقرير المجدول` | Open as manager after schedule | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-06 | Admin | `:has(#tl-radm)` | Sign in with an admin account on the Intelligence in Motion home: «إدارة المنصة» shows near the action row and in the user menu, and opens the administration screen; sign in with a normal account: neither is there | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-07 | Admin | `tla-idle` | Open «إدارة المنصة»: the title reads so and no bar is fixed at the bottom; edit a user's name and apply: the bar appears with one waiting change and both buttons can be pressed; cancel all: the bar rests again | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-08 | Admin | `tla-home` | Open «إدارة المنصة»: the start page shows six actions; press «أضيف مستخدم»: the people group opens with the form; press «البداية» then «أرجّع البيانات لنسخة سابقة»: the platform group opens at the data log, with the story settings folded behind one row; leave and open again: the start page | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-09 | Admin | `ADM-S3` | On a phone open «إدارة المنصة», then «الناس»: each user is one block about half the earlier height with its actions underneath; press «تعديل»: the form is one column and no field runs off the screen | NFR-SEC-06, RISK-02, RISK-03 |
| FR-ADM-10 | Admin | `ADM-S4` | Choose English and open the administration screen: Users and Groups are under People, activity under Activity, notices and the scheduled report under Contact; on a phone open the permission matrix: it scrolls sideways and the user name stays in view | NFR-SEC-06, RISK-02, RISK-03 |
| FR-NOT-02 | Notifications | `function nPump` | Raise ten mixed messages within half a second at 390 and 1440 px: no card overlaps another, the limit holds, failures are visible at once; hover a card past its time: it stays |  |
| FR-NOT-03 | Notifications | `TL_NOTIFY_CLOSE` | Print the Transactions report where printing is blocked: one preparing card in the shared place, gone when the final message arrives; the final message can be closed |  |
| FR-UX-38 | UX | `tl-overlay` | On a phone open Transactions, switch to Facilitations and tap the second dock item: Facilitations changes page; press Escape with the switcher open: it closes and its button has the focus |  |
| FR-UX-39 | UX | `TL_NAV_HIST` | Open Transactions, two pages, then Facilitations: Back walks the same places in reverse down to the home page; Forward returns |  |
| FR-UX-40 | UX | `TL_IMAP_LINK` | Paste #p=simp&t=<page> before sign-in: that page opens and Back goes to the home page; a link to a system the user does not hold opens nothing; reload on a page returns to it |  |
| FR-UX-41 | UX | `crumbCover` | Press the system part of the path: the other systems are listed and choosing one opens it; open a header menu with the keyboard and move with the arrows; open the offices map in full screen: Tab does not reach the path |  |
| FR-NOT-01 | Notifications | `dismissed notifications are kept in localStorage and IndexedDB` | Publish notice; dismiss; sign in again |  |
| FR-DATA-01 | Data update | `مركز تحديث البيانات` | Run update; inspect network: only encrypted payloads | NFR-PRIV-01, ADR-0005 |
| FR-DATA-02 | Data update | `disposals data upload (tasrofat.xlsx)` | Upload sheet; weekly totals match source | NFR-PRIV-01, ADR-0005 |
| FR-DATA-03 | Data update | `معالجة ملف حجز المواعيد` | Process file; output has counts only | NFR-PRIV-01, ADR-0005 |
| FR-DATA-04 | Data update | `simp_prep.py + simp_xl.py` | Compare totals with Python output | NFR-PRIV-01, ADR-0005 |
| FR-DATA-11 | Data update | `ملفات من أي جهاز` | On a second computer: drop the week's files, check the recognised list, publish; figures match a folder update; simph/state.json updated | NFR-PRIV-01, ADR-0005 |
| FR-DATA-05 | Data update | `reta_update.js` | Load report; figures match slides | NFR-PRIV-01, ADR-0005 |
| FR-DATA-06 | Data update | `run2.py/build.py` | Load PDF; figures match | NFR-PRIV-01, ADR-0005 |
| FR-DATA-07 | Data update | `live data refresh` | Publish while signed in | NFR-PRIV-01, ADR-0005 |
| FR-TSRF-01 | Disposals | `data-tab="readings"` | Each tab renders with data |  |
| FR-TSRF-02 | Disposals | `الإجماليات الأسبوعية` | Sum check against daily.csv |  |
| FR-TSRF-03 | Disposals | `CR-2026-244: collection bridge` | Unit check: effects sum to the difference for every week pair; card visible in the weekly tab in Arabic and English, desktop and phone |  |
| FR-TSRF-04 | Disposals | `CR-2026-245: usual range of` | Unit check on constructed series: a small move in a stable indicator alerts by range, a large move in a volatile one alerts by the fixed limit and is marked inside its range, steady growth raises no alert; readings tab in Arabic and English |  |
| FR-TSRF-05 | Disposals | `CR-2026-250 (Phase II, P-04): concentration across tax offices` | Node check against a direct recomputation (top 5, top 10, 80% count); card renders in Arabic and English, desktop and phone, and the measure switch works by keyboard |  |
| FR-TSRF-06 | Disposals | `CR-2026-251 (Phase II, P-06): inspection backlog in days` | Node check: days = backlog / (4-week inspections / 28), shares and furthest reason on a constructed case, small cell suppressed; cards render in Arabic and English, desktop and phone, figures at AA contrast |  |
| FR-TSRF-07 | Disposals | `CR-2026-254 (P-18): period comparison as slope tiles` | Local test: ten tiles for weeks and months, none when both periods are the same, the provisional flag shown for an unfinished month and hidden for a finished week; Arabic and English, desktop and phone |  |
| FR-TSRF-08 | Disposals | `CR-2026-256 (Phase II, P-07): leadership brief for Transactions` | Local test: seven lines with figures equal to the source calculations; Arabic and English, desktop and phone |  |
| FR-TSRF-09 | Transactions | `CR-2026-258 (P-19): a rate no longer shares` | Local test: each bars-and-rate chart renders two canvases whose plot areas have the same left and right edges and each has one value axis; the governorate chart is a horizontal bar chart with seven labelled rows; desktop and phone, no page errors |  |
| FR-TSRF-10 | Transactions | `CR-2026-260 (Phase II, P-05): registration cohorts by channel` | Local test with synthetic channel figures: 16 weekly rows plus the total; totals and the newest row equal an independent sum of the injected figures; cells under 5 registrants are hidden; no horizontal overflow on phone; Arabic and English, no page errors |  |
| FR-TSRF-11 | Transactions | `CR-2026-261 (Phase II, P-12): scenario lab` | Local test: the baseline column equals an independent calculation from the last four weeks at two horizons; save three, the fourth is refused with a message; remove and load work; the sensitivity rows are sorted by range and the inspection driver is reported as not changing payments; Arabic and English, desktop and phone, no page errors |  |
| FR-TSRF-12 | Transactions | `CR-2026-263: trans_value in the sheet is in piasters` | Local test with synthetic raw sheets in piasters: the parsed and merged aggregate carries vu and its three and six bands equal an independent banding on pounds, while the summed value equals the raw sum; the foreign buyers chart shows thousand-pound labels and the note without vu and million labels with it; no page errors |  |
| FR-TSRF-13 | Transactions | `CR-2026-266: the disposals sheet carries tax due and transaction value in piasters` | Local test with synthetic raw sheets in piasters: the new aggregate's tax and value equal the sheet sums divided by 100 and carry mu; an aggregate stored without mu reads back equal to the new one, twice in a row, with the stored text unchanged; an aggregate held as an object is marked on first read; the governorate card shows the corrected amount; no page errors |  |
| FR-RETA-01 | RETA | `RETA runtime adapter` | Open RETA; all sections render |  |
| FR-RETA-02 | RETA | `النسخة الجديدة` | Compare one day manually |  |
| FR-SIMP-01 | Simplified regime | `«التسهيلات الضريبية»: نماذج التسجيل` | Totals equal simpr/index.json st counts | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-02 | Simplified regime | `بحث مشفّر + حكاية الرقم` | Look up a known number | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-03 | Simplified regime | `صفحة التقارير الأسبوعية` | Download a week; opens in Excel | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-04 | Simplified regime | `«الأنشطة»: اختيار نشاط أو أكتر + تصدير الشركات` | Pick 2 activities; counts match; export opens in Excel | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-05 | Simplified regime | `«المسجلين في الفاتورة»: موقف ممولين التسهيلات من البوابة` | Upload sheet; lookup shows status; tab totals add up | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-06 | Simplified regime | `القراءة التحليلية (CR-2026-219)` | Open Facilitation > Analytical reading: the alerts card lists SAP and Excel applications when the latest week differs from the four-week average by more than 15% (or says there are none), shows how many of the week's applications are still under review, and the three messages match the totals on the leadership view. | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-07 | Simplified regime | `CR-2026-249 (P-03): forecast range` | Local test against an independent recomputation of the replay on the same data: range, median error, bias and table rows identical; Arabic and English, desktop and phone | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-08 | Simplified regime | `CR-2026-252 (P-09): decision-time service level` | Local test against a direct recomputation of the cumulative shares and pending-age shares; Arabic and English, desktop and phone | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-09 | Simplified regime | `CR-2026-253 (Phase II, P-11): e-invoice adoption funnel` | Unit check of rates, gaps and ordering on a constructed statistics object; card renders in Arabic and English, desktop and phone | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-10 | Simplified regime | `CR-2026-255 (P-10): review signals` | Local test against the expected order and shares on constructed figures; Arabic and English, desktop and phone | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-11 | Simplified regime | `CR-2026-257 (P-07): leadership brief for Facilitation` | Local test: the brief's forecast, range, decision-time bands, signals and weekly change equal the figures on the forecast, speed, risk and reading screens for the same data; Arabic and English, desktop and phone | NFR-PRIV-01, ADR-0007 |
| FR-SIMP-12 | Simplified regime | `CR-2026-259 (P-19, part 2): a series that used a second value axis` | Local test: each of the three charts renders two canvases whose plot areas share the same left and right edges, each with one value axis, and the caption names the lower series; the panels survive the periodic redraw; Arabic and English, desktop and phone, no page errors | NFR-PRIV-01, ADR-0007 |
| FR-TSRF-SIM-02 | Real estate disposals | `«التوسّع لمحافظات جديدة»: محاكي تشغيل التصرفات في محافظات تانية` | Pick 2 governorates at 60%; totals match per-governorate rows |  |
| FR-PAY-01 | Payroll | `«منظومة المرتبات»` | Non-super user cannot see card | RISK-03 |
| FR-PAY-02 | Payroll | `CR-2026-262 (P-19, part 3): a series that used a second value axis` | Local test with synthetic payroll and foreign-buyer figures: each of the five charts renders two canvases whose plot areas share the same left and right edges and whose points sit at the same horizontal positions, each with one value axis; desktop and phone, no page errors | RISK-03 |
| FR-MON-01 | Monitoring | `تبويب «رصد»` | Grant monitoring; tab appears | ADR-0008 |
| FR-MON-02 | Monitoring | `إنذار مبكر` | Open analysis tab | ADR-0008 |
| FR-MON-03 | Monitoring | `أدوات الشغل` | Use each tool | ADR-0008 |
| FR-MON-04 | Monitoring | `شغّل رصد الآن` | Trigger run; counter progresses | ADR-0008 |
| FR-MON-05 | Monitoring | `مواضيع الرصد` | Add topic; tab appears; run counter lists the topic; pause hides tab | ADR-0008 |
| FR-MON-06 | Monitoring | `حكاية الرصد` | Open monitoring; click «حكاية الرصد»; scenes play with figures matching the monitoring tabs; no names shown. | ADR-0008 |
| FR-CHAT-01 | Collaboration | `المحادثات (Supabase)` | Send message between two users | ADR-0008, NFR-PRIV-02 |
| FR-REP-01 | Reporting | `deck engine` | Generate; compare with original deck layout |  |
| FR-REP-02 | Reporting | `Excel export for every table` | Export a table |  |
| FR-AN-01 | Analytics | `اسأل عن بياناتك` | Ask a supported question |  |
| FR-AN-02 | Analytics | `موديلات التحليل العشرة` | Enable a model; output shown |  |
| FR-AN-03 | Analytics | `freshness, leadership summary and alerts` | Stale data produces an alert |  |
| FR-UX-01 | Experience | `ملخص الصباح، لوحتي` | Use each |  |
| FR-UX-02 | Experience | `زرار اللغة في أول كل صفحة` | Switch to English |  |
| FR-UX-16 | Experience | `CR-2026-201: نصوص الواجهة اللي كانت لسه عربي` | Switch to English on every screen and check no Arabic interface text remains; switch back to Arabic on the same screen |  |
| FR-UX-03 | Experience | `TAX Lens v2 shell` | Press Ctrl+K |  |
| FR-UX-04 | Experience | `metric help` | Hover ⓘ |  |
| FR-UX-05 | Experience | `حارس الرسومات` | Load platform with missing series |  |
| FR-STORY-01 | Story | `«مصر بتنوّر»` | Play story | RISK-02 |
| FR-STORY-02 | Story | `ضبط الحكاية + أصوات ElevenLabs` | Generate voice; play as user | RISK-02 |
| FR-STORY-03 | Story | `نطق الأرقام بالعامية المصرية` | Play story; check TL_STORY_TEXTS: 1.84 مليار reads «مليار وتُمنُمِيّة وأربعين مليون», «4 محافظات» reads «أربع محافظات» | RISK-02 |
| FR-STORY-04 | Story | `تشغيل فعلي على مستوى الجمهورية` | Play story as rasha; check TL_STORY_TEXTS | RISK-02 |
| FR-STORY-05 | Story | `Plateforme de suivi des systèmes fiscaux` | Play story in EN/FR as rasha; check audio packs | RISK-02 |
| FR-STORY-06 | Story | `سباق المحافظات` | Play tsrf and simp stories in AR/EN; check news, chn, race scenes | RISK-02 |
| FR-STORY-07 | Story | `استديو الحكايات` | Open the tab, queue tsrf ar and simp ar; both render in the background with progress and download as «platform - language - date».mp4 with sound; share a «للواتساب» file; check log entry and absence of money figures in ext | RISK-02 |
| FR-STORY-08 | Story | `فيلم العروض` | Open «استديو الحكايات», choose «فيلم العروض» in English; preview runs as one continuous take; download renders an MP4 with the figures and narration | RISK-02 |
| FR-STORY-09 | Story | `canvas.cnb` | Play the leadership story; the backdrop moves continuously and changes angle at each chapter | RISK-02 |
| FR-STORY-10 | Story | `نسخة مختصرة` | As a user in an enabled group: open the studio, untick scenes, download; only the external edition is offered without internal permission | RISK-02 |
| FR-STORY-11 | Story | `grant_studio` | Tick «استديو الحكايات» for a user in a group that is not enabled, publish: the studio button appears for that user only, external edition; untick and publish: it is removed | RISK-02 |
| FR-STORY-12 | Story | `STU-6` | Open the Studio, press play on a scene row: the preview starts there and the row is marked; Tab from the menu reaches Download without stopping inside the preview; switch to English: no Arabic interface text remains | RISK-02 |
| FR-STORY-13 | Story | `TL_STORY_CX` | In the Studio choose Transactions, Arabic, landscape and «السينمائي»: the scene list changes to the cinematic order, the preview plays shots on the map with the two marks at the top left, the external edition shows no money figure, and choosing English shows the reason and the current form | RISK-02 |
| FR-GEO-02 | Geography | `3D حقيقي` | Toggle 3D; change metric and mode; select a governorate; dots mode falls back to 2D |  |
| FR-GEO-03 | Geography | `🎙 جولة الوزير` | Press the tour button on any map |  |
| FR-GEO-04 | Geography | `im-gc-of` | Click a governorate; click an office |  |
| FR-GEO-05 | Geography | `إشارة المرور للهدف` | Open goal mode; hover a governorate |  |
| FR-GEO-06 | Geography | `بقت الأولى بدل` | Press play on the timeline |  |
| FR-GEO-07 | Geography | `خريطة مصر الضريبية` | Home → 🗺 خريطة مصر الضريبية; click a system card; switch the measure |  |
| FR-GEO-08 | Geography | `🎯 أهداف المنظومات` | Admin: 🎯 الأهداف on the Egypt tax map; switch to الهدف |  |
| FR-GEO-09 | Geography | `gm_intro` | Egypt tax map: 🎙 جولة الوزير / ▶ فيلم الانتشار |  |
| FR-GEO-15 | Geography | `function geoApproved` | Open Interactive maps: Giza, Luxor and Aswan have the same outlines as on the governorate screen; flow, offices and foreign views show all of Egypt between the bars |  |
| FR-GEO-16 | Geography | `function stackMax` | Tick the forecast on the last observed date: the map does not change; play split columns: the columns grow; choose circles in 3D: the flat map shows with a note |  |
| FR-GEO-17 | Geography | `function syncPlay` | Press play: the button reads pause; exit full screen five times: one rail while open, none after; on a 390 px screen date, total, legend and timeline are all visible |  |
| FR-GEO-18 | Geography | `.tlq[data-n] .tlq-main` | Open the Egypt tax map at 360 px: the map is about 340 px wide with all governorates; the comparison dialog has no clipped edge |  |
| FR-GEO-19 | Geography | `im-gsel` | Open the interactive map, choose a governorate from the list: its card opens; focus the map and press Down twice: the first then the second governorate by the current measure; press Escape: the choice is cleared |  |
| FR-GEO-20 | Geography | `TL_OFC_FIND` | In the browser console TL_OFC_FIND('الإدارة العامة لمأمورية ضرائب بنها اول','القليوبية') returns the Banha 1 row (no point) and never Banha 2; the leadership map offices layer shows no point for it |  |
| FR-GEO-21 | Geography | `tl_imap_eng` | On the Transactions governorates map choose a governorate: its outline and red column appear at once; open the interactive map in column mode and export a picture: the picture shows the same map with its names |  |
| FR-GEO-22 | Geography | `phSheet` | At 390 px open the interactive map and choose a governorate from the list: one card above the rail, the governorate visible above it, the timeline reachable; press the drawer button: the card gives way to the drawer |  |
| FR-GEO-23 | Geography | `fitScene` | Open the interactive map in column mode: the country sits clear of the key, the date and the total; the key colours equal the map; move the timeline: the view does not move; choose a governorate: its name and value stand above its column and the card is beside it |  |
| FR-GEO-24 | Geography | `engFx` | In column mode: press night: the map turns dark with its key; switch the forecast on and go to the last date: columns in the forecast colour with values, and the key says so; press play: columns move smoothly; switch comparison on and press two governorates: both are marked and the comparison fills |  |
| FR-GEO-25 | Geography | `engWant` | Open the interactive map in column mode: names with values stand above the leading columns; Tab to the map and press the arrow keys: the chosen governorate moves through the ranking; on a phone choose a governorate: it shows above the card; set localStorage tl_imap_eng to 0 and reopen: the earlier drawing returns |  |
| FR-GEO-26 | Geography | `__stClose` | Open each rail menu and close it with its ×, with Escape and by pressing the map; choose a shape: the menu closes; choose a governorate: only its card shows; open the drawer from its rail button and close it with its ×; on a phone open a menu over a chosen governorate: one sheet above the rail, the governorate visible above it |  |
| FR-TSRF-14 | Transactions | `ids:['geo','imap','ofcmap','frn']` | Open the Map section: the switch lists the four views; Foreigners opens its page with Foreigners selected; Interactive shows no Foreigners switch in its top bar |  |
| FR-GEO-10 | Geography | `غرفة العمليات الموحّدة` | Home → 🖥 غرفة العمليات; first sign-in of the day |  |
| FR-GEO-11 | Geography | `من غير إحداثيات منشورة` | Egypt tax map: 📍 المأموريات |  |
| FR-GEO-12 | Geography | `الفرصة الضايعة` | Egypt tax map: click a system, a governorate; 🗺 الأقاليم, ⚖ مقارنة, ⬇ صورة |  |
| FR-GEO-13 | Geography | `CR-2026-264 (ADR-0016): Egypt in Focus, the one map engine` | Local test with a synthetic aggregate: the engine mounts and hides the SVG map; hover shows the governorate and value; a click selects it, updates the card and zooms; switching the measure updates the legend; the column view sets the pitch; with the library blocked the SVG map stays visible; Arabic and English, desktop and phone, no page errors (the platform's dark theme is switched off, so the engine's dark palette is not exercised) |  |
| FR-GEO-14 | Geography | `CR-2026-267 (ADR-0016): the governorate shapes are drawn by the one map engine under the SVG` | Local test: the base layer mounts over the same box as the overlay and the previous shapes are hidden; hovering a governorate shows the screen's tooltip and a click selects it and a second click clears it; closing removes the engine and reopening mounts it again; with the library blocked the previous shapes stay visible; no page errors. The phone layout of this screen is unchanged and still cramped |  |
| FR-UX-10 | UX | `الخريطة لحد` | Open a platform map with stale map data; hover the (i) on a KPI |  |
| FR-UX-11 | UX | `التقارير والبيانات` | Open any platform; Home → 📋 حالة البيانات; Ask about a governorate |  |
| FR-UX-12 | UX | `TAX Lens · Lens (CR-2026-196` | Open the app with ?lens; change the period; click a KPI; pick a week and a governorate; sort, export, press Esc |  |
| FR-UX-13 | UX | `قالب المنصات الموحّد (CR-2026-197` | Open the app with ?lens; enter each platform; open every section and view chip; switch trend granularity and metric; export CSV |  |
| FR-UX-14 | UX | `تجربة الاستخدام والحركة (CR-2026-199` | Open the app with ?lens; check one toast at a time, «المزيد» menu, «وضع العرض» with arrows and Esc, the floating button, the chart/table switch, the first-visit guide, and the login screen; repeat with reduced motion |  |
| FR-UX-15 | UX | `CR-2026-200: 'lens' = تصميم Lens` | Assign Lens to one user and to a group from الإدارة → المجموعات; sign in as an assigned and an unassigned user; use «الشكل الحالي» and «جرّب التصميم الجديد» |  |
| FR-UX-17 | UX | `Per-user assignment (CR-2026-203)` | Assign «Intelligence in Motion» to one user from الإدارة; sign in as that user and reopen the portal: the new sign-in screen shows; sign in as an unassigned user: the current design returns |  |
| FR-UX-18 | UX | `signed-in shell: top bar, home stage, platform index (CR-2026-204)` | Sign in as an assigned user on a phone, a laptop and a large screen: the home shows the stage and the numbered index and a platform opens from it; sign in as an unassigned user: the home is unchanged |  |
| FR-UX-19 | UX | `platform pages: flat header with the signal line, underline tabs, quiet side navigation (CR-2026-206)` | Sign in as an assigned user and open each platform: header, tabs and side navigation follow the design and every tab opens; repeat on a phone; sign in as an unassigned user: pages are unchanged |  |
| FR-UX-20 | UX | `content surfaces: hairlines instead of shadows, flat navy counter, narrative marked by the red line (CR-2026-207)` | Open عرض القيادة as an assigned user: cards have no shadow, the counter is flat navy and every figure shows in full; as an unassigned user the view is unchanged |  |
| FR-UX-21 | UX | `Home trend (CR-2026-208)` | Sign in as an assigned user with data: the stage line follows the first tile's 12-week series and carries its title; tiles show every figure in full; as an unassigned user the home is unchanged |  |
| FR-UX-22 | UX | `Chart polish (CR-2026-209)` | Open a platform as an assigned user: header figures show in full in a ruled row and chart tooltips are dark navy; switch the design off: charts return to the current style |  |
| FR-UX-23 | UX | `analysis tabs: flat filter bar, tables with an ink header rule and tabular figures (CR-2026-210)` | Open التحليل الأسبوعي and a tab with a table as an assigned user: the filter bar is flat and tables follow the design with every value in full; as an unassigned user they are unchanged |  |
| FR-UX-24 | UX | `Facilitation and Media Monitoring content surfaces: hairline cards, flat figure tiles, summary marked by the red line (CR-2026-211)` | Open التسهيلات and الرصد as an assigned user: cards have no shadow and every figure shows in full; as an unassigned user both are unchanged |  |
| FR-UX-25 | UX | `top bar fits its buttons (CR-2026-214)` | At 390px wide on the live platform with real data: no text touches the screen edge, no figure note ends with an ellipsis, no horizontal scroll, and all top-bar buttons are visible. |  |
| FR-UX-26 | UX | `English reads left to right (CR-2026-215)` | On the live platform in English with the design on: sentences end with their full stop on the right, the side menu is on the left, labels and menu items are left-aligned and no page scrolls sideways; switching back to Arabic restores the right-to-left layout; a user without the design sees no change in either language. |  |
| FR-UX-27 | UX | `one short fade and its header with a short rise (CR-2026-216)` | On the live platform with the design on: opening a platform shows one short fade; the platform menu has a hairline and 12px corners; with reduced motion set the page simply appears; nothing shifts after the animation ends. |  |
| FR-UX-28 | UX | `one menu shape for every platform (CR-2026-217)` | On the live platform with the design on: the side menu of each of the two platforms shows at most six sections with the same names; Trend over time shows one switch with week, month and compare; returning to a section restores the last cut; every analysis reachable before is still reachable; a user without the design sees the previous menu. |  |
| FR-UX-29 | UX | `home in the selected language (CR-2026-223` | On the live platform with the design on: the figure in focus equals the first tile's main figure; pointing at another sheet changes the figure in focus to that tile's; each sheet shows the same figures as its tile; Enter and Story open the same targets; phone width stacks the sheets with no sideways scroll; English reads left to right; a user without the design sees the previous home. |  |
| FR-UX-30 | UX | `selected language on analysis screens (CR-2026-224)` | On the live platform with the design on, Facilitation > Trend over time > Week: the figure in focus equals the first row of the weekly table, the scale ends equal the lowest and highest week, clicking a row magnifies it and clicking it again restores it; sections have a top rule and no card border or shadow; a user without the design sees no change. |  |
| FR-UX-31 | UX | `Home on one screen (CR-2026-229)` | On the live platform with the design on at 1440x900 and 1366x768: the page height equals the window height and the footer ends at the bottom edge; every home action (leadership story, tax map, data status and the rest) is visible beside the weekly news and can be clicked; a user without the design sees the previous home. |  |
| FR-UX-32 | UX | `CR-2026-231: الوزارة ثم المصلحة` | On the sign-in screen and the home footer, desktop and phone: the two seals have equal height, the eTax plate is shorter than the seals and placed after them, and nothing overflows sideways. |  |
| FR-UX-33 | UX | `CR-2026-233: the collected total` | On the live platform with the design on: the collected total shows the same value as before inside brackets with no sideways scroll on desktop and phone; the Media Monitoring title, source chips, topic tabs, story button and pin button are all readable on the light field and work as before. |  |
| FR-UX-34 | UX | `floating buttons on phones (CR-2026-234)` | On a phone-width window with the design on: no two floating buttons overlap; after scrolling down they are hidden and content is uncovered; scrolling up shows them again; on desktop and for a user without the design positions are as before. |  |
| FR-UX-35 | UX | `CR-2026-236: small red labels` | Measured on the built app: every text and background pair on the home passes AA; focusing a sheet button with the keyboard brings that platform into focus and Enter opens it; on a 390 pixel window the sheet buttons measure 44 pixels or more in height. |  |
| FR-UX-36 | UX | `CR-2026-238: without the design the chats button` | On a phone-width window signed in as a user without the design, with the chats button floating: no two floating buttons overlap and they stay visible while scrolling; on desktop positions are as before. |  |
| FR-UX-37 | UX | `CR-2026-239. The platform redraws its side menu` | Recorded frame by frame on the built app while opening three sections: no frame without the six sections; the marker passes through intermediate positions; the focused section keeps the focus after activation; a user without the design is unaffected. |  |
| FR-AN-20 | Analytics | `CR-2026-198: آخر يوم في التسهيلات` | Open Lens: simp trend shows the partial last day note; tsrf monthly shows the partial month comparison; pay trend shows break notes; tsrf risk shows المستحقات |  |
| FR-AN-21 | Analytics | `CR-2026-247: KPI dictionary` | Node check: every calc.field named in the dictionary exists in the output of tsrf_calcs.js; card renders 15 entries in Arabic and English, opens by keyboard, no overflow on a phone |  |
| FR-AN-22 | Analytics | `tlp-cht` | On the weekly collections chart press Right twice: the line under the chart names the week and its value; open the values table: the same numbers; open the large view and press Escape |  |
| FR-AN-23 | Analytics | `ex-say` | Open Transactions, leadership tab: the sentence gives the rate, the week and the change in percentage points; the chart of registrants and disposers per governorate shows counts without a pound sign |  |
| FR-GEO-01 | Geography | `دليل مقار الضرائب` | Search an office |  |
| FR-LAUNCH-01 | Events | `وضع حفل الإطلاق` | Start ceremony mode offline |  |
| FR-UX-06 | Experience | `رأس وشريط موحد لكل منصة` | Open each platform with ui=lux; same header and order; every button opens the original feature |  |
| FR-UX-07 | Experience | `@keyframes tlxIn` | Watch entrance and press; enable Reduce Motion and reload: no animation |  |
| FR-UX-08 | Experience | `تصميم 2027 العالمي (ui=lux)` | Set ui=lux for one user; only that user gets the new design |  |
| FR-UX-09 | Experience | `اللون والخط من نفس الرقم المعروض` | tsrf +79.4 M with collections above last week shows green |  |
