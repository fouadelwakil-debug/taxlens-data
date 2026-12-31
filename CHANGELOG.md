# Changelog

Format: `version` · date · CR · summary · IDs affected.

## CR-2026-480 · The full review before the official opening (app 202612310439)
- **Date:** 2026-12-31 · **Class:** Minor (what is shown, said and pressed: no key, right, published figure, trust boundary, external service or vault schema) · **IDs:** FR-UX-93, FR-UX-94, FR-UX-95, FR-UX-96, FR-RETA-05 (new); FR-AUTH-03, FR-AUTH-04, FR-UX-03, FR-UX-39, FR-REP-01, FR-REP-02 (amended) · **Request:** «أنا عاوز تراجع التطبيق كله مراجعه دقيقه لكل الوظائف والعمليات والخصائص والشاشات والحركات … علشان هيشتغل رسمي خلاص»
- **How it was looked at:** every page of the five systems, the home page, the windows, the administration page and the first visit, at the sizes of a computer, a laptop, an iPhone, an Android phone, a small phone, a phone on its side and a tablet, in Arabic and English; every button pressed; the same pages with other figures (what stays the same was written by hand) and with the calendar moved to January; the files the platform gives, opened and read.
- **Real-estate tax said things its figures did not say.** Two charts («القنوات», «تصنيف الوحدات») changed their words and not their picture when their buttons were pressed, because Core Taxation carries parts of the same name. «الحمل حسب القناة» drew three figures typed into the program. Sentences, notes, recommendations and the dates of the goals named channels, governorates, hours and days that were true of one old report. All are now worked out from the open report, on the pages and in its PowerPoint and PDF.
- **Deleting a saved report or an action** happened for every user at one press; it now asks first, and says so when it could not be done.
- **The daily report of Real-estate tax could not be opened from anywhere** since 12 December; its button is back on «تحديث البيانات», in both languages.
- **PowerPoint files:** the paragraphs had no direction of their own, so a sentence that starts with a number («187 يوماً منذ الانطلاق») or ends with a stop was in the wrong order; signs stand before their numbers; axis numbers and narrow columns are no longer cut.
- **An open page whose access was changed** stayed on show behind a browser's box until somebody pressed OK; it now closes at once, and the sign-in page says why. The same for the half hour without use.
- **Less from the internet:** the repeated check brought down the whole data file every minute (about 180 MB in a working day on each device); it now asks whether it is the same.
- **Counted words** follow their number everywhere («يومين», «5 محافظات», «20 يوم»).
- **Back and Forward** drew the side menu twice, one over the other, and on a slow phone Back could go to a home page nobody had opened.
- **A phone on its side** got the wide layout in the height of a phone; it now gets the phone's.
- **Pictures for downloading:** that of «خريطة مصر الضريبية» came out empty; those of the maps stayed in Arabic in an English page.
- **Search** opened with «no result» before anything was typed and did not know a word without its hamza; it is one search now, of platforms and pages.
- **Windows** take the focus, keep it and close on Escape (several did not). The closed chats panel is out of the keyboard's way. «تحديث البيانات» is not offered to an account that may not update.
- **English:** Core Taxation, the daily summary, the charts, the year report and the sentences worked out from figures are complete; opening Core Taxation no longer stops the English of the home page.
- **Administration page:** the browser can no longer put the account's saved password in the fields of the GitHub key and of the log's key.
- **Small:** a change that rounds to nothing has no sign («-0.0%»); «قصة الأسبوع» keeps its chart on a phone; the search box of «لوحة النهارده» hides what does not match; exported tables have every column; the operations room and the interactive map no longer put one thing over another; two missing placeholder files of the data folder; the owner's list of changes has its missing lines since CR-2026-469.
- **The number:** 475 and 476 went to the laptop copy, which was being made at the same time; 477 to 479 are left free for it.
- **Removed:** `tl_cmdk.js` (the older command bar; the search took its place).
- **Tests:** `design/official-480/tests/` (11 files), now part of `tools/run_all_tests.sh`; each fault was seen on version 202612301742 first.
- **Not checked:** a real iPhone, iPad or Mac, the owner's own accounts and figures, sound by ear, and paper.

## CR-2026-476 · «ربط جهاز»: one place to link a laptop, a phone or a tablet, and the laptop linked by mail (no change in the app, the vault or the PC's server programs)
- **Date:** 2026-12-31 · **Class:** Architectural (a mailbox password on a kind of machine that had none; no change to encryption, keys, users, permissions, the vault or the services used) · **IDs:** ADR-0048 (new), ADR-0047 (amended), RISK-55 (new), RISK-54 (amended), NFR-AVL-04 (amended), ADR-0045 (unchanged, used for the laptop too), RISK-52; roadmap 17 (rewritten) · **Request:** «نعمل برنامج صغير كدة لعمليات الربط … ويعمل خطوات الربط بالكامل من جهازي»; one mailbox for a person's three devices, with a choice of what to let go; «لا نسخة اللاب توب تشتغل بالايميل بردة»
- **On the PC:** the icon «ربط جهاز». A name, a Gmail address, its 16 letters from Google and a number, once; a tick on laptop, phone, tablet; «جهّز». It makes the flash and rehearses it, makes the squares, and walks through each device's steps with a picture of its screen, saying when the device has answered.
- **«الأجهزة المربوطة»:** each mailbox with its devices and whether they have the last publish; a device more on the same mailbox without typing it again; letting go of one device, or of the mailbox with all of them.
- **The laptop** asks for the number once, takes its updates from the owner's PC by mail, and answers. With no line to the mailbox, «بعدين» opens the platform and it asks again next time. Its mailbox password and key are locked by Windows; the flash carries only the square.
- **The owner's guide** is the same page for his phone, with the pictures; the old icon «فلاشة اللابتوب» opens the new program.
- **Tests:** on made-up files, accounts and a made-up mailbox. `laptop/tests/t_link.py`, 89 checks here: the program from its form to letting go, with a laptop, a phone and a tablet on one mailbox, what each receives, and the guide walked through at two sizes. On a real Windows (Windows Server 2025, Edge; workflow `laptop-test`): `t_mail.py`, 18 checks (flash, number, link, a publish by mail while the platform is open, the icon, letting go, the lock on the disk) and `t_laptop.py`, 86. Not tried yet: a real Gmail account, a real Android phone, the owner's own PC.

## CR-2026-475 · A copy of the platform on a Windows laptop, brought on a flash drive (no change in the app, the vault or the PC's server programs)
- **Date:** 2026-12-31 · **Class:** Architectural (a new kind of device holds a copy, outside the owner's hands; no change to encryption, keys, users, permissions, the vault or the services used) · **IDs:** ADR-0047 (new), RISK-54 (new), NFR-AVL-04 (new), ADR-0027, ADR-0030, ADR-0035, ADR-0041, ADR-0045 (unchanged, beside it); roadmap 16, 17 (new) · **Request:** a laptop, a phone and a tablet with the platform on them, away from the office, in a few minutes and a few presses; «موافق ابني» on the architecture review
- **On the PC:** `Laptop-Flash.cmd` in `Documents\TaxLens`: a page that makes the flash drive by itself when one is there, writes only what changed, reads it back and rehearses it («الفلاشة جاهزة، واتجرّبت»).
- **On the laptop:** a double click on «TAX Lens» on the flash: the copy goes into the user's own folder, the platform opens in a window of its own, and an icon stays on the desktop. It works with no connection and takes what is published when there is one. No administrator rights, nothing at start-up.
- **Simpler than the plan he approved:** no number and no mailbox. The laptop reads what the online edition reads, so there is no secret on the flash or on the laptop.
- **When a laptop refuses a program from a flash,** the online edition opens by itself.
- **Phones and tablets with Android** need nothing new: the square that is taken along (ADR-0045) serves both. Its pages were looked at in a browser at the size of a phone; the app itself has run on tablets only, not yet on a phone.
- **Tests:** `laptop/tests/t_laptop.py`, on made-up files and throwaway accounts: 63 checks here, 70 on a real Windows (Windows Server 2025, Edge; new workflow `laptop-test`): the flash and what is on it, the first and the second start, the icon, sign-in, who may ask for what, a newer publication, a forged and an older vault, no connection, a flash taken out, changed or older, another program in its place, an antivirus that holds files, taking it off, the page on the PC. The 23 tests of the tablets, the mail and the drive on the published version: 22 passed; `test_tablet` stopped on GitHub's limit for questions from this machine.

## CR-2026-474 · The five stories filmed, made in the Studio from the week's own figures (app 202612301742)
- **Date:** 2026-12-30 · **Class:** Architectural (a new kind of sealed file, the picture packages of the films, and how their keys arrive; no new outside service, right, user bundle or vault field) · **IDs:** FR-STORY-23, FR-STORY-24 (rewritten), FR-STORY-25, FR-STORY-26 (new), FR-STORY-02 (amended); RISK-15, RISK-16 (amended), RISK-53 (new); ADR-0046 (new), ADR-0013, ADR-0014, ADR-0032 (amended) · **Request:** the films of the second form were poor in movement and analyses; 3D models refused; the filmed scenes accepted film by film on 29 December 2026; «موافق» on the architecture review; «هنضيف المعلق وهيبقة بيسجل اوتوماتيك اول ما البيانات تتغير» on 30 December 2026
- **«الحكاية السينمائية» is now a film over filmed scenes** for Transactions, Facilitation, Payroll, Real-estate tax and the leadership briefing: 15 to 21 scenes and about three minutes each, with a short cut and a leadership cut of about a minute. Every figure comes from the platform's data on the device at the moment the film is made. «الحكاية الأصلية» stays the default and is not touched; other languages stay on it.
- **Outside edition** of Transactions, Facilitation and the leadership briefing: no money, no pace, no fall, no date of a total passed, floors and whole shares only. Payroll and Real-estate tax have no outside edition: their films are for accounts that may have the inside one.
- **Pictures in sealed packages** (`film/`, 25 to 46 MB a film; not copied to the internal server or the tablets, where the film is read from the internet), opened in memory with a key that lies in the platform's own sealed data. The administrator puts the keys in place once, with one press in the Studio («ركّب أفلام الحكايات»).
- **The narrator «العمدة»** says one short line over each scene, from the figures the scene shows. His lines are recorded by themselves after the data change, only those whose figures changed, on the device of the administrator who holds the voice key. A scene whose figure changed and is not recorded yet has no voice, never an old figure; a scene waits for its line; the outside edition has lines of its own. The Studio says how many lines wait and can record them at once.
- **Fewer languages recorded by themselves** (the owner, 30 December 2026: «احنا هنسجل أوتوماتيك عربي وإنجليزي وباقي اللغات» on request): after the data change the original stories are recorded in Arabic and English. French and German are recorded when the administrator asks, from the Studio or the story settings, after seeing what it takes. Until then a French or German scene whose figure changed shows its words without a voice. When the credit ends in the middle, what was recorded is now kept for these stories too; before, the lines of that language recorded in that run were lost.
- **A slow device** sees the preview at half the size of drawing by itself; the file is always made whole.
- **Dropped with the drawn form:** the score computed on the device, the 4K file, and the drawn maps, landscapes and thread.
- **Tests:** `design/filmed-stories/tests/`: every figure on every scene against an independent calculator, on the usual data and on changed data; the Studio from choice to file for the five films; the press that puts the keys in place; a missing or changed package; accounts limited to the outside edition; the narrator with a stand-in voice, in both engines.

- **Mended on the way:** the dates on the four sails of the leadership film, which the approved file did not show; a week without a report is told as so many days with what really came in them; labels that met when the figures changed; the still in the Studio's frame, which could stay with the story chosen before when one went quickly from one to the other.
- **Checked** on made-up data in Chrome's engine and in Safari's; **not checked:** a real iPhone or Mac, the owner's own figures, the real voice of the new lines (none is recorded before the release), and the sound by ear.

## CR-2026-473 · The faults of the full test of 28 December, and the empty charts of the iPhone (app 202612290225)
- **Date:** 2026-12-29 · **Class:** Minor (display and touch only: no key, right, published figure, trust boundary, external service or vault schema) · **IDs:** FR-UX-90, FR-UX-91, FR-UX-92 (new); FR-AN-22, FR-UX-56, FR-UX-89, FR-REP-02, FR-GEO-25, FR-STORY-05 (amended) · **Request:** «صلحهم كلهم» on the report of the full test, and «انشر لما تخلص»
- **Charts on an iPhone or an iPad (found while the list was being mended; the full test had missed it).** In Safari's engine a chart that was made while its page was closed stayed 0 wide: most charts of Real-estate tax were empty, and those of Facilitation and Payroll were narrower than their cards. On a right-to-left page Safari gives as the left margin of the canvas all the room left beside it, and Chart.js takes that off the room it may use. While the room is measured the canvas now fills its box (`tl_chartguard.js`). 57 views had such a chart at the size of an iPhone; none has now, also after the phone or the tablet is turned.
- **Important:** (1) five charts of Real-estate tax that lie on their side said the number of the row (0, 1, 2) in place of the value, in the values table, on a press and in the Excel file; the charts themselves were right. The sign of a figure below zero now also stands on its left. (2) The admin page stayed drawn under every other page when it was left by the menu of systems; the shell now closes it first, and it asks about a change not applied yet. (3) The first screen of a story had no way out without a keyboard: it has «رجوع».
- **Medium:** (4) the interactive map stopped for a measure many governorates share one figure of; (5) the operations room of Real-estate tax was under the top bar and its title was navy on black; (6) the bar at the foot of a phone lay over the small pictures of the report window; (7) in a full view on a short screen the chart lay over its reading line and buttons.
- **Small:** (8) names of Excel files; (9) the window of goals on a small phone; (10) English of the Data Centre, the update screen and the guard (`tl_en6.js`); (11) the bars under the charts, the note buttons and the Excel buttons come with the page and not a second or two later, when they pushed it down; (12) without internet the report says so in words; (13) «ماذا لو» of the interactive map on a phone; (14) a cut table head in the performance cards; (15) the clock of the operations room; (16) three table heads that were white. Also: when the files of its extra figures cannot be fetched, the story of Facilitation asked for them without end and never opened; it now opens without them.
- **So it does not come back:** `tools/ci_phone.py` also stops a release when a chart says the number of a row in place of its value or a story cannot be left before it starts, and `tools/ci_test.sh` walks Real-estate tax once more with made-up figures. `design/faults-473/tests/` holds one check for each fault; each was seen to fail on version 202612281926.
- **Checked** on made-up data in Safari's engine at the sizes of an iPhone and an iPad, and in Chrome's at the sizes of an Android phone and a computer. **Not checked:** a real iPhone.

## CR-2026-472 · On a phone the bar at the foot of the page stands still (app 202612281926)
- **Date:** 2026-12-28 · **Class:** Minor (display only: no key, right, trust boundary, external service or vault schema) · **IDs:** FR-UX-48 (amended) · **Request:** a recording from the owner's phone: «الشريط اللي تحت ده عمال يتحرك وفيه رعشه»
- **What was wrong:** the bar left the screen when the page went down more than 6 pixels between two scroll events, and came back when it went less. A page that slows down by itself after a push of the finger crosses that line again and again, so the bar jumped up and down many times a second.
- **Now** it stays in its place all the time. The end of every page stays clear above it, as before.
- **So it does not come back:** `tools/ci_phone.py` scrolls a page that slows down and stops the release when the bar moves; on the version before this one it finds the bar in 26 places.
- **Checked** in Safari's engine at the size of the owner's phone (440 by 956), in three systems, and in Chrome's. **Not checked:** a real phone.

## CR-2026-471 · On a phone every button that is seen can be pressed, and the story is in reach (app 202612281900)
- **Date:** 2026-12-28 · **Class:** Minor (display and touch only: no key, right, trust boundary, external service or vault schema) · **IDs:** FR-UX-89 (new); FR-UX-50 (amended) · **Request:** «عندي مشكله كبيره جدا ان التطبيق علي الموبايل مش بيشتغل بشكل سليم ولا كل الزراير بتبقه شغاله وحتي الحكايه مش ظاهره علي الموبايل»
- **The row of analyses** (registration channels, processing speed, activities, the week's story and the rest, in Transactions, Facilitation, Real-estate tax and Payroll) could be seen on a phone and not pressed, in every browser, since the header of 12 and 13 December (CR-2026-348, 368 and 369): the band it stands in lets a finger through to the page, and only the row beside it had been given its touch back. A computer never showed it, because there the analyses are in the side menu.
- **«الحكاية»** inside a system stood on a phone only at the end of the sheet behind the lens. It now stands under the name of the system, on every page of it, for whoever may play it. On a computer nothing changes.
- **On an iPhone** the slider of the interactive maps lay over the speed button and the forecast tick; the button «يلا نبدأ» of the daily summary fell under the edge of a small screen, where nothing could be scrolled; and in the administration the words of the studio's button were cut. All three are right.
- **So it does not come back:** `tools/ci_phone.py` opens every view of every system at the size of a phone, with touch, before each release, and stops it when a button that is seen cannot be pressed. It finds 40 faults in the version before this one.
- **Checked** on made-up data, in Safari's engine (iPhone 15, 8 and SE, iPad Mini) and in Chrome's: every button of the four systems, the home page, its menus, the studio and the administration was pressed. **Not checked:** a real phone, the maps with the network, and the pages with the owner's data.

## CR-2026-469 · «الحكاية السينمائية»: a second, optional way to film a story, beside the films as they are (app 202612281814)
- **Date:** 2026-12-28 · **Class:** Major (display and use only; one library added to the lazy list of ADR-0011; no key, right, trust boundary, external service or vault schema) · **IDs:** FR-STORY-23, 24 (new); FR-STORY-13, 21 (amended); ADR-0013 (amended) · **Request:** the owner's written directive of 28 December 2026: a complete second film experience, optional, with the original films untouched and still the default
- **«استديو الحكايات»** asks one more question after the story: «أسلوب الإخراج». «الحكاية الأصلية» is what was there, and stays the default. «الحكاية السينمائية» has its own preview, scenes, three lengths, files and saved choices, for the four systems and the leadership story, in the languages of each story.
- **How it tells:** a question, its evidence, then the answer; each part comes when it is said. Light is its language: a point of light always stands for a stated number of people, transactions, requests or declarations. Each system has its own picture: the path from registration to payment and the river of collections (Transactions), the gate of five days (Facilitation), how many in every hundred file (payroll), a city with a building for each governorate (real estate tax). The leadership story shows the systems one at a time, then side by side, gives each a short chapter, and ends with what was reached. No film names something to follow, a step to take or who should act (the owner's decision, 28 December 2026). The film is cut on the bars of its music, and ends on its own last picture with the two marks.
- **What it works out:** the pace of the last four weeks against the four before (last year only when three windows agree), how much of a rise in collections came from the number of transactions, the units outside the pilot governorates, in about how many weeks the payroll gap could close at the present pace (a sum with its range, never a date), and a tested forecast with its error and range. A scene whose measures disagree is left out, a correction in the data is told as «تحت المراجعة» and never as a fall, nothing is given a cause, and what looks doubtful is told to the person who makes the film, not to its audience.
- **Outside the Authority:** no money, no fall, no gap and no internal remark, written, drawn or carried in the film's data; totals are said as «أكتر من» a round floor, in wide steps where a total can go down; which scenes are there does not depend on the figures, so a blank tells nothing.
- **Voice and music:** the voice is recorded only when the admin asks, in its own files; until then the words are written on the picture. Every film uses the platform's recorded track, inside and outside (the owner confirms that his subscription allows it); when it cannot be read, a score is made on the device.
- **Verified:** see design/cinematic-intelligence/docs in the source repository.

## CR-2026-470 · The weekly pace of the payroll screens is right where a report is missing (app 202612281720)
- **Date:** 2026-12-28 · **Class:** Minor (one calculation; no key, right, trust boundary, external service or vault schema) · **IDs:** FR-PAY-04 (new) · **Request:** «صلح منصه المرتبات», after the difference was found while the figures of a story were being checked and put to the owner
- **What was wrong:** the pace is taken over the last eight periods between two reports, and each period counted once whatever its length. Where a report was missing, two weeks weighed as one, so the pace leaned to the shorter periods.
- **Now:** each period weighs as many days as it lasted. With a report every seven days the figures are what they were (a figure may move by one where the clock changed in the period, because days are now whole days). It is stated on «التطور», «النماذج والتكامل», «التوقع» and «قصة الأسبوع», and the forecasts there are made from it. The bars of each period, the other platforms and the films are not touched.
- **Verified:** see FR-PAY-04.

## CR-2026-468 · Every screen on one scale of sizes and colours; «إدارة المنصة» and «استديو الحكايات» rebuilt so nobody gets lost in them (app 202612261230)
- **Date:** 2026-12-26 · **Class:** Major (display and use only: no key, right, trust boundary, external service or vault schema) · **IDs:** FR-UX-85 to 88 (new); FR-ADM-07 to 16, 18 to 23, 25 to 28, FR-STORY-17, 21, 22, FR-UX-31, 49, 55, 60, 67, FR-GEO-10, 17, 18, FR-DATA-14, NFR-ACC-01 (rewritten or measured); ADR-0024, ADR-0043 (where the screens are now) · **Request:** «عاوزك بصفتك خبير في المنصات دي تراجع الشكل لكل الشاشات والمقاسات والالوان… وعاوز صفحة ادارة المستخدمين واستديوا الحكايات تتراجع كويس جدا لانها كبيرة جدا وماليان خصائص كتيرة وبتوه وانا بستخدمها». He saw the pictures before and after, and published after his yes.
- **«إدارة المنصة»** opens on the users: one search, one list, one line a user. A press opens him beside the list, in two short questions, «بيشوف إيه» and «بيعمل إيه»; the screens of one platform open as a second step. About forty controls are in view where there were 342. One bar at the bottom says who was changed and publishes. Four tabs in place of eleven cards: users, activity, messages, settings (one row each, one open at a time). Every field of the older form is still there, and what is read and saved is the same.
- **«استديو الحكايات»** asks four questions beside one preview (which story, where it will be shown, the language, the length), then one line says what will be downloaded, how long it is and how fresh its data is, and two buttons follow. Scenes, order and voice are a page of their own. Twenty-five controls in view where there were 208.
- **Every screen, and the windows over them** (data centre, data update, data status, year report, tax map, conversations). Six sizes of text (13 to 24 px) where the source had 22, the smallest 10 px; three heights of buttons; navy for what is chosen and for the main action, red for stopping and deleting only; one look for cards, tables, heads and tabs on the five systems and Media Monitoring (tables had four kinds of head); no row of cards ends with one card alone; drawn icons in place of emoji. One font, Cairo, now inside the app: nothing is asked of Google's fonts, so a tablet without internet shows the same letters. `tools/check_scale.py` stops a release that brings another size or font.
- **On a phone:** the top bar stays in reach while the page moves (a grey strip used to cover it), rows of choices no longer cover the page, a table shown as cards names every figure on the same side of every line, a wide table scrolls by itself while its title stays, a tablet held upright shows tables as tables, and the interactive map has the larger part of the screen, with its tools in two columns.
- **On a tablet held upright, and the tax map at every width:** the sign-in fills the screen, and all the figures of a page stand in rows of two or three where they came one card at a time. The drawing of «خريطة مصر الضريبية» hung out of its box over the cards on tablets, and the cards were cut to strips there and on phones: the map keeps to its box, the cards are whole, and the page scrolls. On a phone its buttons were four rows: they are one row that slides, and the first card is in view under the map. On a phone held on its side the sign-in form stands beside the name with its button in view, the interactive map keeps its seven tools and its time bar inside the window (four tools were out of reach below it), and the operations room shows the figure beside the map.
- **The page holds still (FR-UX-87).** On a phone every chart and table was drawn again each time the address bar hid or came back, and the tables blinked for about four tenths of a second: now nothing is. After a press in the side panel its list jumped back to the top, so on a laptop the page just pressed went out of sight: it stays, the open page is always in view in the panel with its mark, and on phones its tab is in view in its row.
- **On paper (FR-UX-88).** «اطبع الصفحة» printed the bars and floating buttons of the screen over the page, squeezed the page into half the sheet, left the chart of a card that was not on the stage empty, lost the colours of bars and legends, and cut wide tables at the edge; in Real-estate tax it printed the first page whatever page was open. The open page now comes out whole, across the sheet, with its colours.
- **Old faults found and fixed.** In Facilitation and Payroll the lines of a long table showed over its head and above it. Tables of six to fifteen lines hid their last ones in a frame of their own. The register of saved reports had lost the names of its columns on phones, and the first card of every such table too. The full-screen button of a map stood on two figures of its legend. A+ at 125% and 150% squeezed the systems' cards of the home to a strip, their buttons included. The words of an average line stood behind the bars, and a figure below zero had its sign on the wrong side of an axis. A note written on a chart came back only until the page was reloaded; notes written before are found again. The owner's home was 49 px taller than a 1440x900 window, with one tool alone across the page; it fits the window again (FR-UX-31). On a small laptop the two lower cards of the tax map lost part of their figures and stood over the timeline. On a narrower computer window the top bar squeezed its buttons to slivers and pushed the account button off the screen. Figures were written over one another on Real-estate charts. The map's forecast was labelled as the past four weeks. The browser's own error messages reached the reader. «حالة البيانات» ran off the side of a phone, and the window of the data update cut its own button. A member of a data-centre group could be published with no platform to update. In English the page head lacked «تحديث البيانات» and «أدوات المنصة»; tips and axis titles of charts, the map's key, a governorate's card and parts of the administration page, the install window, the window for changing the password, the bookings, the map pages and the sentences that carry figures were still in Arabic, and Sunday was written «Limit» (the text inside Core Taxation and the windows that update the data are still mostly Arabic, as before).
- **Kept, on purpose:** the stories and films keep their stage; the addresses of Google's fonts stay in the page's policy for Google Maps, which loads its own.
- **Checked on made-up data; nothing real read or sent:** the administration page 63 checks, with real publishes into a test copy and the changed people signing in after them; the studio 64; the small things a walk cannot measure 51; printing 26 over 75 pages; every screen and window photographed and measured on a computer (1440x900), on a tablet held upright (800x1280) and on a phone (390x844 in Arabic and in English, and on its side at 844x390); axe-core on 37 pages at two sizes: 0 findings; the home at six sizes, the stage, the side panel, the phone's head and dock, the stories, the interactive maps, the notices, the conversations, what belongs to the owner alone (25), the data centre's work group (17) and Core Taxation (19).
- **The same on the published app, so not of this change:** `interface-tidy/tests/tidy1.py`, `page-motion/tests/page.py` and `nav9.py` stop on things of earlier versions.
- **Not checked:** a real phone or tablet, a screen reader, the owner's own data. In English, Core Taxation and the windows of the data update are still mostly Arabic.
- **After the release:** the published app is the build of this source (`verify_build.sh`: IDENTICAL), signed by the workflow. The portal opens 202612261230 at 1440x900, 800x1280, 390x844 and 844x390 with the sign-in whole and its button in view; the only error in its console is a 404 for `data/core.json`, the data file of Core Taxation, which does not exist yet (asked for since CR-2026-457). The screens behind the sign-in were seen on made-up data only. The tablet app, mail, drive and portal tests on the published version: 23 passed; `test_tablet.py` needed a second run, because GitHub had refused this machine's request (403) during the first.

## CR-2026-467 · One design for everyone: the older design, Lens and the switch between two shells are removed (app 202612251700)
- **Date:** 2026-12-25 · **Class:** Major (no key, trust boundary, external service or vault schema) · **IDs:** FR-UX-43 and FR-UX-17 (rewritten); FR-UX-06, FR-UX-18 to 31, 33, 34, 36, 37, 42, 48, 73, FR-PORT-02 (wording: no more «assigned» or «unassigned» users); FR-UX-08, FR-UX-12 to 15, FR-AN-20, FR-ADM-04 (retired, numbers not used again); ADR-0009, ADR-0020 (amended); RISK-06 (text) · **Request:** «تمام نفذ», the clean-up announced for 25 December when Intelligence in Motion became the design for everyone (CR-2026-335).
- **For users.** Everyone sees Intelligence in Motion, from the first paint of the sign-in screen. Whoever was still on the older design gets it at the next sign-in, with nothing to press. No screen, figure, permission or key changes.
- **For the administrator.** The column and the choice «التصميم» are gone from the users page, from the user's form and from the groups; a group's line says how many members it has. A design recorded earlier is not read, and leaves a user's bundle at the next publish of users.
- **Removed from the app:** the Lens files (`tl_lens.js`, `tl_lens_plat.js`, `tl_lens_ux.js`), with the executive view that administrators could preview with `?lens`; the switch between two shells in `build/unlock.js`, which had nothing left to switch to and still kept the typed password in the page's memory at each sign-in; what a device remembered of the older designs (`tl_im`, `tl_lens*`), taken out of its storage when the app opens. The app file is about 200 KB smaller.
- **Kept, on purpose:** the page of the first shell, which the present one is built on; `app-v2.html`, a second name of the same file that portals, the server and the tablets ask for; `?nomotion` (one page, for support) and `?legacy` (emergency).
- **The test before signing is stricter:** its second user is now an ordinary user, not an administrator, and the walk fails when a platform a user holds does not open, when one the user does not hold does, or when an ordinary user is shown admin or the studio. Before, it went on pressing the menu of the platform before and counted that as walked.
- **Documents:** the guide of the design is no longer about an «opt-in» one; the guide «Lens voice, terms and motion» keeps its words and terms as [Voice and terms](docs/guides/voice-and-terms.md).
- **Tests, on made-up figures:** the walk before signing: the owner (107 steps) and an ordinary user (79), no page error, no blocked request, no secret left on the device; with the rights swapped on purpose it fails, as it should. Every screen photographed and compared with the version before: an ordinary user on a wide screen and on a phone (115 screens each) and an administrator (119): what differs is maps and marks that were moving when the picture was taken. A user whose bundle still says `current`, and a device that remembers the older design, through the portal's own page: the design from the first paint. The admin's people page in Arabic and in English, a user edited and applied. The server, control panel, Data Centre and admin tests (34) pass. On the published version, after the release: the tablet, mail and portal tests pass; the live portal opens in a plain Chromium on a wide screen and as a phone that remembers the older design. **Not checked:** the owner's real accounts, a physical phone or tablet.

## CR-2026-466 · The guide to linking a tablet, in all its ways; the first way works with the new app file again (server programs only; no app.html change)
- **Date:** 2026-12-25 · **Class:** Minor (a correction in the PC's programs, and documents; no key, trust boundary, external service or vault schema) · **IDs:** ADR-0030, ADR-0044 (a line in ADR-0044) · **Request:** «زود الطريق اللي عملناها دي في الدليل بتاع ربط التابلت وبالخطىات التفصيلية لعمليه الربط باشكالها المختلفه».
- **One guide for every way**, step by step in Arabic: which way for which case; beside the PC by scanning; somewhere else on any internet; by the file or the code; a tablet that is linked already; a new mailbox and its app password; Android's questions and a Samsung tablet that refuses; and what to do for each message on the tablet and on the PC. It is `server/README-TABLET-AR.txt` now (it was `server/android-app/README-TABLET-AR.txt`), so «حدّث السيرفر» brings it to the PC and keeps it in step with the programs.
- **Corrected, found while the steps were tried:** the tablets' app file of CR-2026-464 holds programs and no copy. A tablet paired the first way with it took the data by mail and then waited for ever for the platform itself, which went only after a press of «ابعت تحديث المنصة», while its card was green. The same happened to a tablet whose scan was cut and never finished. The PC now sees in the tablet's own answer that it holds no release and sends the platform with the data, by itself; when both are more than one package holds (320 MB), the data goes first and the platform next. Tablets with an earlier app file, which brought their own copy, are sent what they were sent before.
- **Tests:** five new checks in `t_scan.py`; the check of a scan that was cut no longer presses that button; every test that loads the changed programs passes. The first way with the app itself on an Android emulator, by the steps of the guide (`design/tablet-app/tests/emulator/file_on_emulator.py`): the file chosen, the code typed, the data and the platform by mail with no press of «ابعت تحديث المنصة», equal to the PC's copy, the platform open at its sign-in. Not tried: the owner's PC, a real tablet, Gmail itself.

## CR-2026-465 · A tablet linked from any network, a third way beside the two; a brand-new mailbox in the scan form (no app.html change; a new app file for the tablets; the portal gets the page `/t/`)
- **Date:** 2026-12-25 · **Class:** Architectural (ADR-0045), approved by the owner · **IDs:** ADR-0045 (new); ADR-0044 (amended: the form takes a new mailbox); ADR-0017, ADR-0030, ADR-0034, ADR-0037; RISK-40 (text), RISK-52 (new) · **Requests:** «اه عاوز الربط من اي شبكة بس هنا هيبقة السؤال هو انا هقدر افتح صفحة السيرفر من اي نت عادي», «هنعمل دة طريقة تالته», «لو انا بقة هعمل تابلت جديد خالص وبايميل جديد خالص هيكون الوضع ايه».
- **A square that goes along.** «أضف تابلت بالمسح» asks where the tablet is. «في مكان تاني»: a name, a mailbox, a secret number of six digits; the panel mails its list and shows a square good for one tablet and seven days, to photograph, save or send as a link. At the tablet, on any internet: scan, get the app, open, type the number. It takes the whole copy, equal to the PC's, and opens. The panel is still opened on the PC only, and nothing of the PC answers on the internet; the PC may be off and ties the tablet to itself when it is on again.
- **A photograph of the square is of no use without the number**, and once the tablet has answered, neither are the two together: the tablet and the PC move to a key of their own.
- **A tablet that is linked already** gets the new app file from afar the same way, without a number («حدّثه وهو بعيد» on its card).
- **A brand-new mailbox** can be typed in the scan form, for both ways: tried on the PC before anything is made, and nothing about it is typed on the tablet. The scan button is there also when no tablet is registered yet.
- **The first copy comes from the published files**, each checked against the PC's list, not through the mailbox (185 MB); what the PC holds newer travels in the package. The platform can be opened after the first 20 MB while the rest goes on.
- **The portal** has a page for tablets at `/t/`; its service worker leaves that address alone. A browser that still holds the worker of before shows the start page there once, for two or three seconds.
- **Corrected on the way, for every tablet:** an update was lost until the next publish when the app was closed in the moment it was taking it (found on the emulator, where that moment lasts a minute): it is finished now when the app is opened again, with a network or without, and one that closes the app each time is let go after three. An answer of a tablet that was cut while the PC read it counted as refused and was lost until the next one: it is read again now. With a keyboard on the tablet Android laid a grey veil over the whole page of the app; it is gone.
- **The two ways of before are as they were** (their tests passed again). The scan's words no longer say «شبكة المكتب» where any network that both devices are on will do.

## CR-2026-464 · A tablet added by one scan, a second way beside the first; a tablet takes what it missed before it opens (no app.html change; a new app file for the tablets)
- **Date:** 2026-12-24 · **Class:** Architectural (ADR-0044), approved by the owner · **IDs:** ADR-0044 (new); ADR-0030, ADR-0031 (amended); ADR-0038, ADR-0039; RISK-40, RISK-45 (text), RISK-51 (new) · **Request:** «أنا عاوزك تعمل الفكره دي كطريقه تانيه لربط التابلت ونحافظ علي الطريقه القديمه زي ما هي علشان امنع أي مشاكل».
- **One scan.** «أضف تابلت بالمسح»: a name, and the panel shows a square. The tablet's own camera reads it and opens a page from the PC on the office network; the app comes down from there, and once it is installed and opened it pairs itself and takes the whole copy. No Google account, no code, no file. The panel follows each step, then tries the mail path while the tablet is still there. The square is for one tablet, ten minutes without use.
- **A tablet that is paired already** gets the new app file and everything it lacks the same way («حدّثه بالمسح» on its card); its pairing stays. This is also how a tablet with an app file from before 19 December is put right.
- **In front of its holder.** The app opens on its own page: it looks at the mailbox at once, takes the update that waits with its progress, and opens on the latest. It does not hold anyone up: it opens when there is no answer in five seconds or nothing came in for fifteen, and «افتح دلوقتي» opens at once.
- **A mailbox for several tablets.** A tablet added by scanning uses a mailbox that is registered already. Its app password is changed once in the panel («كلمة مرور الصندوق») and reaches every tablet on it inside its sealed packages; the panel says when the old one can be deleted.
- **The first way is as it was:** its button, form, code, file and window, and the packages of the tablets paired that way. No program was added to the list that travels to the tablets.
- **The tablets' app file** is published locked (`tablet-app.bin`) and pinned by its SHA-256 in the signed server programs; the PC fetches it once, when it is first needed. It holds programs and no copy.
- **Tests repaired:** the test mail service dropped about one connection in fifty (its library left them to Python's collector), which now and then made a mail test fail for no reason of ours.
- **App file:** version 202612240800, 37,333,629 bytes, version code 514439, arm64 and armv7, Android 7 and later, signed with the app's existing key (certificate SHA-256 `546ecc66…051101b9`), so it installs over the earlier app and keeps the pairing. SHA-256 `f928962d…0b9b5882`. The key and its password file were copied from the owner's PC for this one build, with his approval, and erased here straight after; their contents were not opened or shown. Everything was tested first with a throwaway key; the programs and the app's own code in the published file are the ones tested.
- **Checked** on made-up copies: `t_scan.py` (new, 102 checks): the square read from the panel's own picture, the page, the ticket in the file with every signed part unchanged, the whole copy, the mail path after it, one code one tablet, a box sent twice, another secret, host or path, a renewal that keeps its pairing, questions on a foreign tablet or a link, the copy cut in several ways, a pull and a publish in the middle, a bad and an older vault, the opening page with the mail away, silent, slow, standing still or cut, one mailbox for several tablets and its password changed; `test_qr.py` (new): 32 codes equal to another encoder's, 200 addresses read as a camera sees them. **On a real Android 11 (an emulator, throwaway key):** Android accepts the file with the ticket in it; the app paired itself, took the whole published copy (272 MB) and opened the platform; it opens again by itself; a link that is not good is refused with a reason; put over the app file of 13 December on a tablet paired the first way, it kept the pairing and took what was missing (246 MB). **The first way and everything else:** the whole local suite was run (`tools/run_all_tests.sh --quick`, 53 parts, the tests of the first way unchanged): 49 passed at once; the other four, the new `test_qr.py` (it asked for one look where a camera has many) and three older tests, were put right and pass. The platform walk was left out: app.html is not changed. The panel's new parts in two themes, two languages and two widths: an automatic accessibility check found nothing, no console errors.
- **Older tests brought up to date:** `test_dc_admin.py` and `test_dc_group.py` stopped at the second press the admin screen has asked for since CR-2026-460 when the conversations are out of reach; `test_dc_online.py` read the new copy before the page had fetched it. The platform was right in all three.
- **Not checked:** the owner's PC (Windows' question about the network), a real tablet's camera, browser and installer (the page allows for browsers that say they are a computer, and for Samsung's Auto Blocker), Gmail with several tablets on one mailbox.

## CR-2026-463 · Tablets that were away catch up in one package; the control panel does by itself what the owner used to press (no app change)
- **Date:** 2026-12-23 · **Class:** Major · **IDs:** ADR-0028, ADR-0030, ADR-0037, ADR-0039 (amended); RISK-38, RISK-40 (text) · **Request:** «موافق علي كل المقترحات» (five suggestions for the panel), and «هتلاقي تابلت الوزير وتابلت رشا متاخرين جدا في التحديثات».
- **Why two tablets were late.** (1) Their app file is from before 19 December and does not know the Data Centre's folder (`data/data`, ADR-0040), added to the copy on 19 December; a package is taken whole or not at all, so they refused every package since. (2) Every package sent while a tablet was closed stayed in its mailbox, about 65 MB each, and the tablet downloaded all of them before it applied any. (3) The owner's network stops port 465 for hours, so many rounds sent nothing, and a sending that was cut in the middle began again from its first message.
- **Now.** A tablet is sent only what its own programs take. One package waits in its mailbox, the newest, with everything in it. Where port 465 is stopped the package is put in the mailbox over port 993. A sending that is cut goes on, at the next round, from the message it stopped at. A tablet with this version's programs reads the subjects first and downloads only the newest package that is whole. A tablet that stays silent for a day has its waiting package renewed every twelve hours, not at every publish. «جهّز ملف للكابل» works with no mail service in reach and writes one file.
- **The panel by itself.** Opening it pulls what is new and then runs the full check; the check runs again every hour, and whenever something it reads changes. What it finds is said in the sentence at the top. «حدّث السيرفر» is one press: the page waits and comes back signed in on the new programs, or on the ones of before if the new ones do not start.
- **A calmer first page:** the sentence, the path and three rows, each one press to its page (17 things to press instead of 27 on the same made-up state). Restart and stop are on «الوصول والأمان»; the count-downs on «التحديثات والنسخ»; automatic pull, starting with Windows, theme, language and closing the panel in one window, «الإعدادات».
- **Plainer words:** a release is said as a date («23 ديسمبر، 12:55 ص», the number stays in the title); why a pull stopped or a tablet refused is said in Arabic; a tablet that is silent is said with since when; an old app file is named; failed sign-ins turn red from twenty; one pull that did not finish is no longer an alarm while a good one is less than two hours old.
- **Windows notifications (new, off until the owner turns them on):** once an hour the server runs the same check and says what needs the owner, once each, never between 22:00 and 08:00; also when the server keeps stopping.
- **Repaired:** since CR-2026-462 every tablet, the up-to-date one too, was shown as lacking the latest publish on the owner's PC, because the PC's own programs (`server-code.*`) were counted; the panel read the whole copy (283 MB) again for each tablet every three seconds; a pull whose connection went silent never ended; a server that did not answer GitHub's number was not asked again for minutes.
- **Tests repaired:** `t_tablet.py` used a helper that was never kept (`forge.js`, written again) and a mail service under its old name; `t_pvpanel.py` still read the panel of before CR-2026-462.
- **Checked** on made-up copies: the panel with GitHub stood in for, in a real browser (`test_control.py`); one press on «حدّث السيرفر» until the page is back, and the case where the new programs do not start (`test_srvupd.py`); what a notification says and when, with Windows stood in for (`test_notify.js`), and its script read by PowerShell 7 without an error; `test_server.py`, `test_gate.py`, `test_lan.py`, `test_lan_security.py`, `test_hist.js`, `test_tablet.py`; the sixteen tests of the tablets and the mail, one of them new (`t_late.py`: the programs of the app file of 13 December take three updates at once, port 465 stopped, a sending cut in the middle); today's platform opened and signed in on the tablet programs of 13 and 16 December; an automatic accessibility check of eight views in two themes and two languages found nothing; `verify_build.sh` IDENTICAL. **Not checked:** the owner's own PC and tablets, and Windows showing a real notification.

## CR-2026-462 · The server control panel redesigned: a work screen first; the withdrawn internet address out of it (no app change)
- **Date:** 2026-12-23 · **Class:** Major (the panel's look and arrangement) · **IDs:** ADR-0028 (amended); ADR-0027, ADR-0041, RISK-38, RISK-50 (text) · **Request:** «انا عاوز اعمل اعادة تصميم بالكامل للوحة»; the design was approved in words («تمام») and the look on a clickable model («موافق»).
- **First page.** One band whose colour is the state of the whole system (calm, needs a look, stopped, an order running), one sentence and at most one button; under it, the path of the latest publish (online edition, server, each tablet), filled in as each takes it; then five rows (server, office network, tablets, portable drive, data and backups), what is coming up and the last events. The band is never calmer than a row under it.
- **Pages.** Eight became five: Home, Tablets, Updates and backups, Access and security, Portable drive. The 3D scene has a page of its own («عرض حي») and its library is loaded only when that page is opened. The log opens from the side on any page. Addresses of before (`#net`, `#boot`, `#backup`, `#log`) still lead to their place.
- **A tablet is green only when nothing of the latest publish is missing on it.** Before, a card was lit while its own line said the platform and the data had not arrived.
- **Internet address (Tailscale) out of the panel:** its row, its part of the scene and the orders `net-on` / `net-off`. The emergency lock signs everyone out and closes the office-network door, as before; now it says so plainly when it could not close it.
- **Repaired:** «ابعت للتابلتات» sent to the first tablet only, now to every tablet that lacks something, one after the other; dates and times on the Arabic page followed the browser's language; the light theme lost some colours. The full check names the buttons as the page does and says its counts in proper Arabic.
- **Unchanged:** every other order and the question before it, who may open the panel, what it records, no outside address.
- **Checked** on a made-up site: `server/test_control.py` (all pass; new checks for each point above), `test_lan.py`, `test_lan_security.py`, `test_srvupd.py`; every page looked at in light and dark, Arabic and English, at 1440, about 1000 and 390 wide. **Not checked:** the owner's own computer, where it arrives with «حدّث السيرفر».

## CR-2026-461 · The milestones scene shows the last milestone, the one the narrator names (app 202612230055)
- **Date:** 2026-12-23 · **Class:** Minor (one story scene; no figure, narration, key, permission, vault schema or external service) · **IDs:** FR-STORY-13 (amended) · **Request:** the owner asked for the fix («صلحها») after hearing that the scene drew seven milestones while the narrator named an eighth.
- **Cause.** The internal Transactions story can reach eight milestones; the scene kept the first seven, so «1 مليار جنيه متحصلات» was spoken and never shown.
- **Fix.** All eight are drawn, in Arabic and in the other languages, in the Transactions story and in the leadership story that reuses the scene. The narration text is unchanged, so nothing is recorded again. Videos already downloaded keep the old scene.
- **Checked** on made-up data: `design/cinematic-form/tests/miles_all.py` (fails on the previous source, passes now) and `tools/ci_test.sh`.

## CR-2026-460 · Chat and Media Monitoring belong to the owner, opened by him per user; his chat sign-in repaired (app 202612221811)
- **Date:** 2026-12-22 · **Class:** Architectural (who gets a chat-server session, and the owner's signed sign-in) · **IDs:** ADR-0043 (new); ADR-0021, ADR-0025 (amended); FR-ADM-28, 29, FR-AUTH-23 (new); FR-ADM-17, FR-MON-01, FR-CHAT-01 (amended); RISK-12 (closed) · **Request:** the owner approved the change to `provision` and asked for chat and monitoring to be his alone, closed for everyone else, with a switch in the platform settings.
- **Server (live since 2026-12-22, before the app):** `provision` version 9 and migration `20261222_chat_monitoring_owner_only`. Five members were closed; no message, task or monitoring item was deleted.
- **App.** A card in «إدارة المنصة» ← «المنصة» with two switches per user. Monitoring no longer comes with being an administrator or with a group.
- **Repair.** A users publish made without the chat had dropped the owner's chat profile, and the edit had changed his chat secret. He now gets in with his signature, and his next publish makes the missing profiles.
- **Prevention.** Publishing without the chat stops once and warns; editing a user keeps his secrets.
- **Checked** on made-up accounts: `backend/supabase/tests/provision_test.mjs`, `design/chat/tests/owner_rights.py`, `tools/ci_test.sh`. Not checked: the owner's real sign-in.

## CR-2026-459 · Core Taxation: a card on the home page, no system codes, six new analyses (app 202612221729)
- **Date:** 2026-12-22 · **Class:** Minor (presentation and calculations on data already in the box; no key, permission, vault schema or external service) · **IDs:** FR-CORE-05, 06, 07 (new); FR-CORE-01 (amended); ADR-0042 (amendment) · **Request:** the owner asked for the missing home card, for no code to show anywhere, and for more analysis.
- **Home card** for a user who has the key; its figures are kept out of shared stories, summaries, the week's news and messages.
- **Codes** are cut out of form, case, status and office names; types that then read the same are shown as one; a type with no name says so.
- **New screens:** the journey of a form, rejection, automatic approval with a what-if, work standing still, fair comparison of offices, one office against another; and a list of the first things to know on the overview.
- **Checked** on made-up reports: `design/tl3/tests/core/fcore_site.py` (desktop and phone), `tools/ci_test.sh`. Not checked: the real form and case names.

## CR-2026-458 · The look developed: charts at their real scale, one opening, a new operations room, four movements (app 202612221343)
- **Date:** 2026-12-22 · **Class:** Major (presentation only; no data, calculation, key, permission, vault schema or external service) · **IDs:** FR-UX-81, 82, 83, 84 (new); FR-UX-33, 46, 47, 49, 58, 75, 79, FR-GEO-10, 14, 33 (amended); ADR-0016 (amendment) · **Request:** the look development plan the owner approved, published once at its end; the turning platform cards on the home page stay as they are.
- **Charts.** Payroll: failed forms by sector moved from a compressed to an even axis with the values written; weekly increase drawn as two named lines instead of 76 bars; amounts and counts start at zero; sectors in three steps of navy. Facilitation: the «what if» distribution, on a compressed axis, is drawn as dots. Transactions: the latest week is dark and the others light. Real Estate Tax: overlapping names on the scatter charts are left out, and the peak-hour sentence no longer prints «undefined» when an hour has no name. Every chart whose axis does not start at zero, or is compressed, says so under it. Platform colours on the side menu, Egypt map, operations room, leadership page and customised page follow the home cards; the story films keep their own colours. A governorate change below -100% is written «الإجمالي اتراجع».
- **Opening.** Five platforms open the same way (name and date, one sentence, main figure in brackets, three figures); other views keep one line. The white strip beside the side menu is gone. Home tools in two named groups. Dates and clocks use the same digits as the figures.
- **Operations room.** The whole of Egypt with nothing over it, the system in turn on one side and all systems on the other; one alert at a time; a phone gets the same parts in one column. A system without figures by governorate is no longer skipped. The status scene shows the same payroll figure as the map scene. An alert's card stays on screen (it could jump back to the top of the page). On the Egypt map page the left cards no longer overlap.
- **Movement.** Four uses only (FR-UX-84). Endless pulses, the shine on headers, rising blocks, the navy disc and the word-by-word title are gone.
- **Checked:** 72 charts before and after with no figure changed, home cards identical, `fcharts.py`, `fopen.py`, `tools/ci_test.sh`, desktop, tablet and phone widths, English.
- **Release note:** the first release run stopped at the docs check, before signing, because FR-UX-47 named code that this change removes; its anchor was moved to the page layer and the run repeated.
- **Known:** Core Taxation screens are still mostly in Arabic when English is chosen; Media Monitoring keeps its own header. The Transactions sentence with the average collected per hour and per day stood in the old counter card and is not shown on the leadership view any more.

## CR-2026-457 · Core Taxation platform «الميكنة الشاملة», owner only (app 202612211941)

- New platform `core` with its own AES key, made when an admin first gives it to a user and publishes users, kept in the platform key box; given by name only, never through «all platforms» and never to a data owner (ADR-0042).
- Five screens: overview, forms, cases, offices (with a profile per office) and data quality; tables sort, open a detail and export to Excel.
- «تحديث البيانات» reads the forms and cases reports from the «Core Taxation» folder, or as dropped files recognised by their columns, and aggregates them on the device; each grand-total row is checked against the sum of its rows. The guard shows forms and cases totals before and after.
- Sign-in opens only the boxes that exist, so the key can be given before the first update.
- Local test builds write a platform key box too. Tests: `server/test_core.py` (19), `design/tl3/tests/fcore.py` (35), made-up reports only.
- IDs: FR-CORE-01..04, ADR-0042.

## CR-2026-456 · Less work while a screen is idle (app 202612211821)
- **Date:** 2026-12-21 · **Class:** Major (changes how every write to the page is handled; no data, no key, no vault schema, no external service) · **IDs:** FR-UX-80 (new) · **Request:** the owner chose performance with no change to the look, then wrote «انشر».
- **Measured before (local test build, made-up data):** on an idle screen about 55 attribute writes a second repeated the value already there (title, aria-label, class, hidden) and woke the page's observers, which wrote the same values again; the side-menu marker restarted an 800 ms animation twice a second and never stopped. The earlier layout-shift figure of 0.665 was the measurement's own fault (moves without a press were counted as shifts); measured with a press before each move it is 0.002, so nothing was changed for it.
- **Changed:** `web/tl_quiet.js` (new, loaded second): drops exact repeats of safe attributes, classList add/remove/toggle, title, hidden, className, ariaLabel and single-text-node textContent; `web/tl_im_side.js`: the marker returns when it is already on the open section; `web/index.html`: one script line (taking it out restores the old behaviour).
- **Result:** idle processor work 3.8→2.2% (home), 7.1→3.9% (Transactions), 8.3→2.2% (Facilitation), 9.9→2.8% (Payroll); 41→9% on a four-times slower processor.
- **Checks:** `fq.py` 11 checks; today's screen tests (`f13c`, `f13f`, `f14c`, `f15b`, `f16`, `f17b`) and the year-in-review test `hasad.py` passed with the guard on; `test_cr443`, `test_dc_admin`, `test_dc_group`, `test_datacenter`, `test_dc_more`, `test_dc_shape`, `test_dc_ux`, `test_gate`, `test_control` passed on fresh sites; platform walk 97 + 75 steps, no page errors. `test_dc_approval` times out with and without this change (not investigated). **Not checked:** the interactive map engine, a full story video, the operations room over a long run, real phones and tablets. A screen reader will not re-read a live message written twice with the same text.
- **Left:** 74 polling timers still run (about 2% of the processor); fewer of them means edits across many files.
- **Number:** prepared as CR-2026-455; another session published that number first.

## CR-2026-455 · The internal server's internet address (Tailscale Funnel) withdrawn (docs only; no app change)
- **Date:** 2026-12-21 · **Class:** Architectural (a trust boundary and an outside service removed; the owner's own decision, recorded) · **IDs:** ADR-0027 (amended), RISK-37 (closed), trust boundary 6, ADR-0041, RISK-50
- **Request:** «عاوز تحدث الخريطة المعمارية بناء علي اخر وضع وخلي بالك موضوع taiscale انا لغيته مابقاش شغال».
- **Changed (docs):** ADR-0027 status and an amendment; trust boundary 6 is now the office network; RISK-37 closed; the Tailscale row removed from integrations; runbook §1a and the internal server section.
- **Not changed:** the programs. `6-funnel.cmd`, `7-funnel-off.cmd` and the panel's Funnel row stay, unused; the server keeps treating any proxied request as from outside.
- **Not checked:** the Tailscale state on the owner's PC; this records the owner's statement.
- **Also:** the architecture map artifact updated to the current state (office network, tablets, Data Centre, drive, signed code updates; no internet address).

## CR-2026-454 · Figures at their final value; operations room references and backlog link; studio data date and leadership cut (app 202612211704)
- **Date:** 2026-12-21 · **Class:** Minor (presentation and motion; no data, no calculation, no key, no vault schema) · **IDs:** FR-UX-78, FR-UX-79, FR-STORY-22 (new) · **Request:** findings 15, 16 and 17 of the owner's live review of 21 December; the owner asked for the three to go out in one release and wrote «انشر».
- **Measured before the change (local test build):** while each platform opened, figures passed through other values: 14 in Payroll, 5 in Real-estate tax, 9 in Facilitation, 10 on the Transactions summary.
- **Changed:** the count-up is switched off at its seven sources (`web/tl_motion.js`, `web/tsrf_motion.js`, `web/reta_app.js`, `web/tl_im_page.js`, `web/tl_lens_ux.js`, `web/tl_lens.js`, `web/tl_global.js`); `web/tl_leadmap.js` (the reference beside the status change, the backlog alert as a link that works with the summary's one-card-at-a-time list); `web/tl_studio.js` (data date of the story's sources under the download button, «نسخة القيادة» where the short version is over 90 s).
- **Looked at and not built, because it is there:** Facilitation's period comparison already takes any two date ranges; the four single stories are already 60 to 71 s in their short version; every studio scene already has its own preview button.
- **Not built, no data for it:** the age of the backlog and the owner of the action (the published data holds the total only).
- **Checks:** `f15b.py` 28 checks, `f16.py` 6 checks (run three times), `f17b.py` on the five stories, `server/test_cr443.py`, and the tests of today's earlier releases (`f14c.py` 48, `f13f.py` 33) passed; platform walk 97 + 75 steps, no page errors, run again after two releases from another session were merged in. In the last run of `f15b.py` one check reported a week label changing from «WW16» to «الأسبوع 16»: a label being worded, not a figure. **Not checked:** real data, a real phone, the English interface, a screen reader, the room on a wall screen, a real video download with the leadership cut, the inner screens of Real-estate tax.
- **Number:** prepared as CR-2026-452, then 453; both numbers were published first by another session, so it went out as 454.

## CR-2026-453 · «حصاد العام»: the eTax logo shows on the closing card (app 202612211653)
- **Date:** 2026-12-21 · **Class:** Minor (one attribute on one image; no figure, key or schema) · **IDs:** FR-REP-03 (unchanged) · **Request:** the owner's screenshot of the live page: the partner badge on the closing card had its text and no logo; his «انشر».
- **Cause:** `web/tl_powered.js` hides every image whose alt is exactly «eTax» outside the «Powered by» footer. The closing card's logo carried that alt, so it was hidden on the page (the image and PDF downloads are drawn off the page and were not affected).
- **Changed:** `web/tl_hasad.js`: the logo's alt is «شعار إيتاكس» / «eTax logo». `design/tl3/tests/hasad.py`: a check on the page itself that the closing card shows the eTax logo and both seals (the earlier test rendered each card in a page of its own and so missed this).
- **Checks:** the page test passed with the new check. **Not checked:** the live page with real data.

## CR-2026-452 · «حصاد العام»: a year-in-review report on the home page, built from the platforms' aggregates (app 202612211636)
- **Date:** 2026-12-21 · **Class:** Major (one new page and one home button; no key, no external service or host, no vault schema, no build change) · **IDs:** FR-REP-03 (new); FR-SIMP-13 (read for the year's activities and taxpayers) · **Request:** the owner asked for his «حصاد عام 2026» report to live on the platform, update itself, follow a year he picks, cover the systems he ticks (Transactions, Facilitation, Payroll; Real-estate tax left out by his decision) and keep money figures out unless he turns them on; his «ابدا» twice, then «انشر».
- **Changed:** `web/tl_hasad.js` (new): the page, the three card sets and the downloads. `web/tl_hasad_bg.js` (new): three card backgrounds and the Cairo font the repo already carried for the server panel, embedded (about 0.5 MB) so the cards look the same on screen, as an image and in the PDF with no network. `web/tl_home2.js`: the «🏆 حصاد العام» button. `web/tl_perm.js`: the `home_hasad` switch. `web/tl_en.js`: the English interface leaves the cards alone (they carry their own language). `web/index.html`: two script tags.
- **Rules kept:** counts only, read from the aggregates each platform already holds; a system is offered only when its key is in the user's bundle and its home card is open to him; the money switch is shown only to those allowed the studio's internal edition and is off each time the page opens; the two source systems of Facilitation are not named on any card.
- **Known limits:** the year's activities and taxpayers appear after a Facilitation data update made on app 202612211514 or later (the card says so until then). The Transactions reach figures (governorates, registration channel, appointments) are since launch, not per year; the card says so for any year after the launch year. Payroll reports are running totals: the cards give the level at the last report of the year, and state growth within the year only when no break in the series lies between its first and last report. English activity names need the activities table and stay Arabic until it loads.
- **Checks:** `design/tl3/tests/hasad.py` on the local test build (made-up data): the year figures equal the daily tables; default report and each choice (year, language, systems, money); no collections wording with money off; no identifier-like number and no source-system name on any card; every card fits its frame in both languages; image and PDF downloads; the switches (`home_hasad`, no internal edition, no key); phone layout. Platform walk 97 + 75 steps, no page errors, no CSP blocks. **Not checked:** the page on real data in the browser (the payroll cards were drawn from real totals read on the owner's session and shown to him in the design file); a real phone or tablet; the English activity names.

## CR-2026-451 · Transactions offices directory: the full-screen tools carry names, the way out says «خروج» (app 202612211545)
- **Date:** 2026-12-21 · **Class:** Minor (button presentation in one file; no data, no key, no vault schema) · **IDs:** FR-GEO-41 (new) · **Request:** finding 13 of the owner's live review of 21 December; the owner's «كمل» then «انشر».
- **Reproduced before the change (local test build):** the directory opens in full screen, and up to 1700 px wide the seven tool names were hidden, leaving icons; the exit was «✕» alone.
- **Changed:** `web/tsrf_ofcmap.js`: a short name under each icon in full screen (حدود، منطقة، قارن، ضغط، عرض، ضبط), an exit that reads «خروج» with a red outline as on the interactive map, English short names for the English interface.
- **Checks:** `design/tl3/tests/f13f.py` 33 checks passed at 1366, 1024 and 390 px; platform walk 97 + 75 steps, no page errors. **Not checked:** the bar over a loaded map (the map does not load in the test environment), a real phone, the English interface.
- **Not reproduced, not changed:** crossing Delta labels on the interactive map. The engine already rejects a label that would cross another label or column; the test environment draws the map with the fallback drawing, where three captures showed no two labels crossing. The engine drawing the owner sees was not run.
- **Number:** written in the source as CR-2026-450 on the work branch, renumbered before release because another session published CR-2026-450 first.

## CR-2026-450 · Facilitation: requests, taxpayers and activities counted per year; the detailed records keep their submission dates (app 202612211514)
- **Date:** 2026-12-21 · **Class:** Major (one new field inside the simp dataset, one reading rule in the data step; no key, no external service, no top-level vault key) · **IDs:** FR-SIMP-13 (new) · **Request:** the owner's year-in-review report needed the 2026 activities; the owner's «اه ابدا افي التعديل» then «انشر».
- **Found before the change:** the dataset held activity counts for all time only (`actG`), so one year's activities could not be read from the platform. The detailed records published on 20 December carried no submission date on almost every SAP form: the data step kept a date only when the sheet cell was a number, and that file's dates arrived as text.
- **Changed:** `web/etl_simp.js`: a new `actY` in the simp dataset, one entry per submission year: requests (SAP, Excel), distinct taxpayers, requests with no activity, and the 40 largest activities with their counts. Counts only; an activity with fewer than 5 requests is not written. `web/etl_simpx_worker.js`: the submission and change dates of a form are read the way the dashboard reads them (number, text day-first or year-first, date cell) and stored as a day serial; a cell that is not a date stays empty.
- **Checks:** `tools/test_simp_year.js` (new, made-up rows; in `tools/run_all_tests.sh`): per-year counts equal the daily tables, taxpayers counted once per year, activities under 5 hidden, no registration number in the table, dates kept for the four cell forms. Platform walk on a test build 97 + 75 steps, no page errors. **Not checked:** real data. `actY` and the healed dates appear only after the next Facilitation data update made on this version; until then the screens are unchanged. No screen reads `actY` yet.

## CR-2026-449 · Transactions: same-days comparison for a partial period; what-if difference strip and full reset (app 202612211508)
- **Date:** 2026-12-21 · **Class:** Minor (a new reading of day-level rows already in the bundle; no formula changed, no key, no vault schema) · **IDs:** FR-UX-77 (new) · **Request:** finding 14 of the owner's live review of 21 December; the owner's «كمل» then «انشر».
- **Found before the change:** the difference of each what-if result from the baseline was already on every tile, so that part of the finding was not a gap. Two things were: the «الأساس» button put the sliders back and left the duration, and under 900 px the tiles sit under the sliders, out of sight while a slider is moved.
- **Changed:** `web/tsrf_app.js` (same-days switch beside the partial-period note, for months and weeks; headings and table heads name the periods), `web/tsrf_extras.js` (strip of the scenario against the baseline, shown through an IntersectionObserver only while the sliders are on screen and the tiles are not, kept above the phone bar; «رجّع كل الاختيارات»), `web/index.html`, `web/style_10.css`, `web/tl_im_fold.js` (English strings).
- **Checks:** `design/tl3/tests/f14c.py` 48 checks passed at 1366 and 390 px; platform walk 97 + 75 steps, no page errors. **Not checked:** real data, a real phone, the English interface, the downloaded file itself (the table rows it is written from were checked). Facilitation has its own comparison and what-if screens and was not changed.

## CR-2026-448 · Transactions maps: the chosen governorate goes with the user to the next map screen (app 202612211424)
- **Date:** 2026-12-21 · **Class:** Minor (one new module; a session value per platform; no formula, no key, no vault schema) · **IDs:** FR-GEO-40 (new) · **Request:** finding 13 of the owner's live review of 21 December; the owner's «كمل» then «انشر».
- **Reproduced before the change (local test build with made-up governorates):** Alexandria chosen on «المحافظات والمأموريات», then «تفاعلية» opened on «كل المحافظات»: each map screen kept its own choice.
- **Changed:** `web/tl_geo_carry.js` (new): reads the screen's governorate list when the user leaves through the side menu, the row, the tabs or the breadcrumb, and sets it on the next screen's list through that list's own change event. One carry per move; anything the user presses on the new screen first cancels it. No interval.
- **Checks:** `design/tl3/tests/f13c.py` passed (four cases); platform walk 97 + 75 steps, no page errors. **Not checked:** the offices directory (no directory data in the test build), the maps by eye, Facilitation and Real-estate tax maps (not wired), a real device. **Left from finding 13:** crowded columns in the Delta and the tool names in the full-screen map.

## CR-2026-447 · The top date chip says when data is old; a weekly rate above 100% carries its reading (app 202612211401)
- **Date:** 2026-12-21 · **Class:** Minor (a state on one chip and one sentence; no formula changed, no key, no vault schema) · **IDs:** FR-UX-76 (new); FR-UX-64 (the indicator dictionary, unchanged) · **Request:** findings 6 and 7 of the owner's live review of 21 December; the owner's «كمل» then «انشر».
- **Found:** the dot of `#v2-asof` in the top bar was green whatever the date, while the page header chip and the home cards already mark old data (`TLX_INFO().old`).
- **Changed:** `web/tl_v2.js` and `web/tl_v2.css`: the chip takes the same rule; old data gives an amber dot and «بيانات قديمة · لحد …». `web/tsrf_app.js`: when the last week's tax collection rate is above 100% the leadership sentence adds the dictionary's reading. The rate itself (week's payments ÷ week's claims) is not changed and is not capped.
- **Wording choice:** «ممكن تخص» (can belong), not a cause: payments are not linked to their claims in the data.
- **Checks:** `design/tl3/tests/f7.py` passed on a test build with a 116% last week and a date 16 days old; platform walk 97 + 75 steps, no page errors. **Not checked:** the green state by eye with fresh data, the chip on the home page with Real-estate tax data, the English interface, a real device.

## CR-2026-446 · Wide displays: the first chart inside the first screen (app 202612211330)
- **Date:** 2026-12-21 · **Class:** Minor (layout rules in one new style module; no content removed, no formula, no key, no vault schema) · **IDs:** FR-UX-75 (new) · **Request:** finding 12 of the owner's live review of 21 December; the owner saw a before/after preview, then «انشر ونفذ», then «انشر» after the measured result.
- **Measured before (local test build, made-up data, 1366×768):** «عرض القيادة» on screen twice (side menu and horizontal row); the first chart of the Transactions leadership view started at 808 px, under the whole screen.
- **Changed:** `web/tl_im_fold.js` (new, styles only): from 1100px with the side menu open, the `.im-nav` row is not shown and `.tlx-hero` is one band (title, date chip and tools on one side, figures on the other). With the menu folded or under 1100px nothing changes.
- **Differs from the preview shown to the owner:** the breadcrumb and the data-date chip stay (the chip is what turns amber for old data); the chip moved beside the title.
- **Checks:** `design/tl3/tests/f12e.py`: Transactions 672 / 714 / 645 / 571 px and Facilitation 435 / 468 / 419 / 386 px at 1366×768, 1280×800, 1440×900, 1920×1080; no header overlap, no horizontal scroll; the row is back at 1024px and with the menu folded. Platform walk 97 + 75 steps, no page errors. **Not checked:** Real-estate tax, Payroll and Monitoring by eye (empty test data), the English interface, a real device.

## CR-2026-445 · The daily summary: notices wait until it closes; a close button at the top; figures shown at once (app 202612211313)
- **Date:** 2026-12-21 · **Class:** Minor (one screen's behaviour; no formula, no key, no vault schema) · **IDs:** FR-UX-74 (new) · **Request:** findings 9 and 15 of the owner's live review of 21 December; the owner's «كمل» then «انشر».
- **Reproduced before the change (local test build, made-up data):** three notices raised while the summary was open were drawn above it (their layer is higher) at the bottom centre, and the element under the pointer at «يلا نبدأ» was a notice, not the button.
- **Changed:** `web/tl_global.js`: `notify()` keeps notices (up to twelve) while a daily summary is on screen and releases them when it closes; the summary has a close button fixed at the top; its figures no longer count up from zero; the summary's inner block keeps within the screen height.
- **Checks:** `design/tl3/tests/f9c.py` at 768 and 560 px height, all passed. **Not checked:** a real phone or tablet, a very long summary, the short welcome (unchanged, it still counts up), counters inside the platforms (the rest of finding 15).

## CR-2026-444 · The Egypt map: «نازلين» only for governorates that fell (app 202612211207)
- **Date:** 2026-12-21 · **Class:** Minor (one panel's wording rule; no formula, no key, no vault schema) · **IDs:** FR-GEO-39 (new) · **Request:** finding 3 of the owner's live review of 21 December (governorates with positive growth shown under «نازلين» with a falling arrow); the owner's «ابدا» then «انشر».
- **Cause:** `web/tl_leadmap.js` took the last three of the ranking as «نازلين» whatever their sign.
- **Changed:** `splitMovers()` in `web/tl_leadmap.js`: risers are positive changes, «نازلين» negative ones; when fewer than three fell the least-growing are listed as «أقل نموًا» with a plus sign; a change that rounds to zero is «ثابت»; percentages carry their sign. The weekly change itself (daily rate of the last week against the week before) is not changed.
- **Checks:** `tools/test_leadmap_split.js` (new, 7 cases passed); the platform walk (97 + 75 steps, no page errors) on made-up data. **Not checked:** the panel on screen with governorate data (the test data has no daily real-estate-tax series), a phone or tablet.
- **Also recorded, not changed:** the same review's note on the loading bar belongs to the portal page (another repository, read-only for this work); the weekly collection rate above 100% is already explained in the indicator dictionary (payments of a week against claims of the same week), and showing that beside the figure is left for the leadership view's review.

## CR-2026-443 · The user editor in three parts; groups in their own view; Studio ready choices; the internal server sends files compressed (app 202612211006, server)
- **Date:** 2026-12-21 · **Class:** Major (presentation of the admin screen and the Studio; a server behaviour; no key, no change in who may do what, no vault schema, no new host) · **IDs:** FR-ADM-27, FR-STORY-21 (new); ADR-0028, ADR-0041 (unchanged) · **Request:** the owner, 21 December: the users and rights screen «بقه كبيره جدا… ومش قادر افرق بينهم», and the Studio to be «اسهل واوضح وانجز»; then «نفذ كل التعديلات وانشرها».
- **Changed:**
  - `web/tl_admin3.js` (new): the editor row is rearranged after the admin screen draws it: three parts, a sentence that says what the user gets, a line of what will change before «تطبيق», the per-screen switches folded with the count that is off, a search and «ورّيني المقفول بس». No input is created, removed or renamed; `build/remote_admin.js` is not touched.
  - `web/tl_admin2.js`: the groups card has its own view («المستخدمين / المجموعات / مصفوفة الصلاحيات»); the shortcuts that add or edit a user go back to the users view.
  - `web/tl_studio.js`: up to three ready choices above the options; edition and purpose lists under «تخصيص»; a shorter opening line. `web/tl_story.js`: the weekly reminder is a mark on the Studio button.
  - `server/taxlens-server.js`: text files are sent gzip-compressed to a browser that asks for it (one compressed copy kept in memory per file version, so the length is known); ranges and other clients as before; a download of 256 KB or more that stops before its end is written to the access log as `ABORT`.
- **Changed from what was proposed:** the per-screen switches were to leave the user editor; they stay, folded, because removing them would end per-user exceptions, which is a change in rights and not in layout. In the Studio the fixed download bar, the summary line and the library were already there and are unchanged. Scene thumbnails and story cards were not built: the test site has no scenes to check them on.
- **Correction:** the count given to the owner before the work (295 switches, 125 in view) counted the whole page and folded parts; for one user on the test site the editor had 23 switches in view of 147, and has 12 or fewer now.
- **Checks (made-up data):** `server/test_cr443.py` (new, passed), `server/test_dc_admin.py` (24), `server/test_dc_group.py` (18; one step added for the groups view), the platform walk (97 + 75 steps, no page errors), `server/test_gzip.py` (new, passed; the test site's app file 6.9 MB goes out as 2.3 MB), `server/test_server.py`, `server/test_lan.py`, `server/test_gate.py`. **Not checked:** the older Studio tests (`design/story-studio/tests`), a real phone or tablet, the English interface, the office network itself (whether the 90% stop is gone is not known until the owner tries it after «حدّث السيرفر»).

## CR-2026-442 · Monitoring: the automatic round no longer dies at the news stage (server function only, no app change)
- **Date:** 2026-12-21 · **Class:** Major (server behaviour; no key, permission, schema or new host) · **IDs:** FR-MON-08 (new); FR-MON-04, FR-MON-05 unchanged · **Source:** owner: «عاوز اشغل الرصد بالكامل اللي علي كل المواضيع لأنه مش شغال بقاله كتير».
- **Found (database and function logs, 2026-12-21):** of the last 12 automatic rounds (twice a day), 8 stayed at «بيقرا الأخبار» 55% and stored nothing; 4 closed (16 Dec twice, 18 Dec morning, 21 Dec morning). In the log of 20 Dec 20:23 the worker shut down 24 seconds into the news stage with no error; on 21 Dec the same stage took 5 seconds. The round asked Google News one keyword after another with no time limit and stored everything only at the end, so one request that never answered cost the whole round. Facebook items stop on 6 Dec and the wider daily round left no trace in the progress table; both are separate work, not this change.
- **Changed:** `backend/supabase/monitor_ingest.ts` (edge function `monitor_ingest`): outside requests give up after 7 seconds; the news requests go out eight at a time; results are stored after YouTube, after the news and after the custom topics; the closing note names news requests that did not answer; rounds left as running for more than 15 minutes are marked «وقفت» when a round starts. The upload handler, the keys, the tables and the hosts are unchanged.
- **Checked before deploying:** the live function (version 16) equals the repo copy; the edited file compiles; the new upload and news helpers run against stand-in sites (one that never answers, one that answers 503, the rest answering): the round finished in under a second with 3 of 11 requests counted as unanswered, nothing sent twice, the same-id-on-two-topics rule kept, an upload error named in the note.
- **Facebook, by hand the same morning (owner: «أنا موافق علي كل طلباتك نفذ»):** the last 15 days of the Real-Estate Tax Authority's official page read through the owner's signed-in browser, read only: 13 posts and reels, 1,393 comments collected (220 marked negative by the function's own rules). The captures went from the page to the function's staging table with a two-hour staging code, then through `fbingest`; the ingest key stayed in the session's workspace and was removed after. **Found and fixed while doing it (function version 18):** a photo post's address lost its `fbid`, so every photo post became one post; the function now keeps it, and also answers `topics` (active custom topics, for the wider round). **Left to clean, waiting for the owner's word:** 134 rows (one post and 133 comments) stored under the merged photo address before the fix; the same comments are stored again under the four right posts. **Later the same morning (owner: «كمل», then «امسح اللي مطلوب»):** the 134 duplicate rows were deleted (1 post, 133 comments, checked before and after). The Egyptian Tax Authority's official page (last 10 days, 44 posts, 240 comments, under the custom topic «مصلحة الضرائب المصرية» except one post moved to transactions and one to facilitation by its text) and a recent-posts search for one keyword each of real-estate tax, transactions and facilitation (61 results, 22 kept after dropping excluded words and posts with no comments that do not mention the topic, 243 comments) went in the same way. Facebook items stored today: real-estate tax 26 posts / 1,532 comments, the custom topic 32 / 236, facilitation 6 / 59, transactions 5 / 25. Posts from people's own accounts are stored with the source «فيسبوك», never a person's name. **Third pass, the same day (owner: «ابد بالتلاته»):** the three groups named in the round's instructions were not found on Facebook under those names; four public groups were read instead (Zagazig real-estate tax, «ضرائب عقارية بدون حذف», Port Said taxes, «قهوة الضرائب المصرية»), their posts of the last one to two days; private groups were left out. Four more keywords per system (12 searches) were read. Of 134 posts, 52 were kept (26 from groups) with 780 comments. Facebook items stored today, all passes: real-estate tax 58 posts / 2,017 comments, the custom topic 34 / 240, facilitation 15 / 155, transactions 14 / 98. Function version 19 stores posts from groups with source type «group». Five photo posts show one comment each that Facebook does not display; they could not be read.
- **Deployed and checked (2026-12-21 09:25):** function version 17, same file as the repo; a round started by the scheduler's own function closed in 20 seconds with 198 items (real-estate tax 94, transactions 28, facilitation 57, the custom topic 24) and no unanswered request; the eight rounds left as running show «وقفت». **Not checked:** a round on a day when Google News does not answer (only the stand-in test covers it). **Open:** Facebook items stop on 6 Dec and the wider daily round does not run: starting a scheduled task from this session was refused with «scheduled task firing is disabled for this account».

## CR-2026-441 · Phone home page: the tools look like the tablet and desktop, and the story studio is among them (app 202612202335)
- **Date:** 2026-12-20 · **Class:** Minor (UI only) · **IDs:** FR-UX-73 (new); FR-UX-48 unchanged · **Source:** owner, from his phone: «تصميم المنصه نفسه مختلف… أشكال الزراير اللي باللوان ده مش موجود علي الجهاز ولا نسخه التابلت», then «عاوز نسخه الموبايل هي اللي تتغير» and «استديو الحكايات يكون ظاهر في الصفحه الرئيسيه».
- **Seen:** on a phone the home tools kept the older solid red and navy blocks, while the tablet and desktop draw them as quiet white pills (HOME-D), so the phone read as another design. The story studio button is hidden from the phone's top bar (it is in the tools sheet, FR-UX-48) and was not on the home page.
- **Changed:** `web/tl_im_shell.css`: up to 900px wide the home tools and the platform-admin link take the white pill of the wider screens. `web/tl_home2.js`: where the phone shell hides the top-bar studio button and the user has it, the home shows «استديو الحكايات» first among the tools; it presses the platform's own button. No data, key, permission or external host is touched.
- **Checked:** on a test site with stand-in home figures at 390px and 1024px: the tools have the same background at both widths, the studio button shows on the phone only and opens the studio, no page errors; `tools/run_all_tests.sh`: 44 passed, among them the platform walk; 3 failed in parts this change does not ship (`test_tablet`: GitHub answered 403 before the wrong-key check; `t_pvpanel`: a control-panel button; `t_cycle`: files sent to the emulated tablet), not run again and their cause not established. **Not checked:** the owner's own account with real figures; the «حكاية القيادة» button (not present on the test site; it takes the same rule).

## CR-2026-440 · Control panel: the overview's sentence no longer runs into the scene (no app change)
- **Date:** 2026-12-20 · **Class:** Minor (panel layout fix) · **IDs:** ADR-0028 (unchanged) · **Source:** owner's screenshot after CR-2026-439: «الكلام داخل في بعض».
- **Seen:** on the owner's wide screen with the scene moved in, the globe sat behind the sentence and the server's label and a tablet label ran through its second line and its «التفاصيل» link. The sentence had been placed over the scene with nothing between them, and the test screens never had an item that high.
- **Changed (`server/control.html`):** a soft band behind the sentence, in the middle only, fades and blurs the scene there; every 200 ms a label of the scene that falls under the sentence (or under its opened details, or under the buttons of the top bar) is hidden, and comes back when the camera moves it clear; a picked label stays. In the scene a waiting tablet reads «مستني رده» (the count that follows on its card is not shown there, so the dangling «من» goes).
- **Checks:** `server/test_control.py` `fails []`, with a new check that no scene label shows under the sentence. Looked at in pictures from the test copy at 1900×945, light and dark, with the scene moved in: the server's label and the top-left label step aside. **Not run:** the owner's own screen.
- **Reaches the PC** as a server-programs update (ADR-0039): «حدّث السيرفر».

## CR-2026-440 · The Data Centre: secondary actions folded, reports grouped, the main bar stays in view (app 202612202130)
- **Date:** 2026-12-20 · **Class:** Minor (layout of the Data Centre screen) · **IDs:** FR-DATA-35 (same aim) · **Request:** the owner, 20 December, after seeing the new update dialog: «موافق اعملها».
- **Changed:** `web/tl_datacenter.js`: in each card the guide, the dictionary, the settings, undo and going back sit under one line «⚙ الدليل والإعدادات والرجوع», which remembers per platform whether it was left open; the compliance record, the committee report, the e-mail summary and the tour sit under one section «📊 المتابعة والتقارير»; the bar with «حدّث البيانات» stays at the top while scrolling. `web/tl_update_center.js`: a file check dismissed quickly returns to the list reliably (it was detected by a timer).
- **Checks:** `server/test_datacenter.py` (28), `test_dc_ux.py` (16), `test_dc_more.py` (13), `test_dc_admin.py` (24), `test_dc_group.py` (18), `test_dc_shape.py` (15, three runs), `test_dc_approval.py` (24), `test_dc_online.py` (14), `test_dc_simpnames.py` (9); the screen looked at on 1280 and 390 pixels. The tests keep the folded sections open through the remembered setting.

## CR-2026-439 · Control panel: a calm overview, folded tablet cards, phone layout; the office door takes modern cipher suites only (no app change)
- **Date:** 2026-12-20 · **Class:** Major (panel design; one TLS setting made stricter; no key, encryption-of-data, vault-schema, build or trust-boundary change) · **IDs:** ADR-0028, ADR-0041, RISK-50 (unchanged) · **Source:** owner: «شاشة السيرفر كلها محتاجة اعادة تصميم … ومايبقاش زحمه», chose «المشهد هو البطل» and «نفذ علي طول»; and his request for a security test of the office address.
- **Number:** the source commit and the comments in the source say CR-2026-438; that number was taken in the same minutes by an app change, so this entry is 439.
- **Why:** the overview showed six layers over the scene at once (status strip, the publish card with its chips over the server itself, floating labels with two lines each, «اللي جاي», the live log, a hint); the same tablet state was said three times; on a phone the title was cut and buttons sat on the status. Each tablet card showed eight to ten lines of detail before its one useful answer.
- **Changed (`server/control.html`, added as one layer; the panel's own drawing and actions are as they were):** the overview has one sentence that says the first thing needing the owner (working now / stopped / a server update waits / the drive / tablets that have not taken the latest publish, by name / tablet alerts / all is well) with one button that presses the action the panel already had; the publish chips, the update and drive lines are under «التفاصيل»; the status strip is not on the overview; a label in the scene shows its second line only where something needs a look (or on hover and when picked); «اللي جاي» and «السجل الحي» are one line each (the nearest count-down, the latest event) and open on a press; the hint fades. Tablets: a card shows name, state, what it lacks, any alert and «ابعت دلوقتي»; times, mailbox, packages and the other commands are under «التفاصيل والأوامر». Inner screens: one centred column. Phone: the bar is laid out in the flow, the scene is clipped to its box, the sentence and its button follow it.
- **Changed (`server/lan-https.js`):** the office-network door takes TLS 1.3's suites and, for TLS 1.2, only forward-secret AEAD suites (ECDHE-ECDSA with AES-GCM or ChaCha20-Poly1305). `server/test_lan_security.py` (new) found that it took ECDHE-ECDSA-AES128-SHA (CBC with SHA-1) from a client that asked for it by name.
- **Security pass on the office door (`server/test_lan_security.py`, 21 checks, on a made-up site with planted canary files and throwaway accounts; 127.0.0.7 standing in for an office address):** TLS 1.0/1.1 refused; no old suite taken (after the fix); 35 paths with traversal, encoding and Windows-path tricks, each with three header sets, return no planted file and no 200 without a session; no write or odd method accepted; wrong sign-ins cut off after five also when each claims another address in a header; an account that does not exist looks like one that does; an oversized body refused; protective headers present and the server software not named; a request that never finishes is dropped; 150 idle connections do not stop it answering; the first door, the panel and the pairing window are not on that address; nothing secret in the log. Noted, not changed: the small loader page has no content security policy of its own on any address (it checks the app's signature before running it; the app carries its policy). Not a substitute for an independent penetration test; the live address itself was not reached from the build workspace.
- **Checks:** `server/test_control.py` `fails []` (updated: the overview's sentence, its button and the folded publish details; a tablet card starts folded and opens; the status strip is reached from another screen); its restart step is timing-sensitive and timed out on some runs with and without this change. `server/test_lan.py` `fails []`, `server/test_lan_security.py` `fails []`. Looked at in pictures from the test copy: overview dark and light at 1440, tablets folded and open, phone at 390. **Not run:** the owner's screen, a real phone or tablet, the English side of the new sentence in a browser. **Open:** on a phone some labels in the scene still overlap (drawn by the scene itself); the inner screens got spacing only.
- **Reaches the PC** as server programs 202612202023 (ADR-0039): «حدّث السيرفر».

## CR-2026-439 · The update dialog without scrolling: fixed steps, one decision at a time, a result card (app 202612202100)
- **Date:** 2026-12-20 · **Class:** Major (layout and flow of the update dialog; no data, key, schema or calculation change) · **IDs:** FR-DATA-35 (new) · **Request:** the owner, 20 December, with a screenshot: he scrolls up and down, misses messages and presses button after button; asked for the screen to be easy, direct, with clear messages and decisions, in the update dialog and the Data Centre.
- **Changed:** `web/tl_update_center.js`: title and four steps fixed at the top; the main button fixed at the bottom with the number of sources chosen and a line on what happens next; once a run or a check starts the list is hidden and only the current message, the decision panel (with its buttons kept in view) and a folded step log show; a result card at the end («✓ التحديث خلص» / «✕ التحديث وقف» with the reason) and one button; the list shows problems first, then sources with an update, and folds unchanged sources into one line; messages that said «فوق» corrected. `web/tl_datacenter.js`: the headline no longer says «كل المنصات محدّثة» while the cards below list missing files; it says how many files are missing this period.
- **Checks:** the dialog walked on a made-up site at 1030 and 390 pixels (decision button in view without scrolling, result card, back to step 1); `server/test_dc_ux.py` (16), `test_dc_shape.py` (15), `test_datacenter.py` (28), `test_dc_more.py` (13), `test_dc_admin.py` (24), `test_dc_approval.py` (24), `test_dc_simpnames.py` (9). Not done: regrouping the Data Centre's secondary buttons (offered to the owner as the next step).

## CR-2026-438 · A source updated from another device is not «فيه تحديث» because of older files here (app 202612202020)
- **Date:** 2026-12-20 · **Class:** Minor (the «فيه تحديث» mark for report folders; no data, key or schema change) · **IDs:** FR-DATA-01 · **Request:** the owner, 20 December: «حجز المواعيد» was updated from another device by a data owner, and on his own device, which holds only older files, it still showed «فيه تحديث».
- **Cause:** each publish replaced the list of published report names with the files of that device, so the older files on another device were names never seen and counted as new (CR-2026-437 covered only the same name with an older time).
- **Changed:** `web/tl_update_center.js`: a report whose name is not in the published list counts as new only when its modification time is later than the newest published report; the published list now keeps the names from every device (the newest 400) and the newest time. `server/test_datacenter.py`: the going-back step waits for the refreshed data before reading it (it read too early about half the time).
- **Checks:** `server/test_datacenter.py` (28, three runs), `server/test_dc_ux.py` (16). Not checked in a browser: the rule itself for report folders. Known limit: a report received late whose file time is older than the newest published one is not marked by itself; tick the source by hand.

## CR-2026-437 · A renamed sheet is offered to confirm; an older copy of a published report is not «new» (app 202612202005)
- **Date:** 2026-12-20 · **Class:** Minor (file check and the «فيه تحديث» mark; no data, key or schema change) · **IDs:** FR-DATA-22 (behaviour widened, CR-2026-429), FR-DATA-01 · **Request:** the owner, 20 December, updating from another device: the SAP file's sheet «rejected» arrived as «Rejection» and was reported missing; and «حجز المواعيد», already updated, showed «5 جديد أو متعدّل».
- **Cause:** «Rejection» is three letters away from «rejected», past the spelling limit, so no guess was offered. Report files were «new» whenever their modification time differed from the published one, and the same files on another device carry another time (here older: 13 December against 20 December).
- **Changed:** `web/tl_shape.js`: a wanted sheet not found is offered, to confirm with a tick, when exactly one unused sheet starts with the same four letters, or when one sheet is missing, one sheet is left and no known columns exist to compare. `web/tl_update_center.js`: a report counts as new or changed when its name was not published before or its modification time is later than the published one.
- **Checks:** `tools/test_shape.js` (26: «Rejection» offered for «rejected»; the one sheet left offered; two unknown sheets not guessed), `server/test_dc_shape.py` (15). Not checked in a browser: the new «new or changed» rule for report folders.

## CR-2026-436 · Facilitation without EXcel DATA: the base is kept, the weekly Template adds on top (app 202612202005, released with CR-2026-437)
- **Date:** 2026-12-20 · **Class:** Architectural (widens the owner-approved exception to rule 1 of ADR-0015: more registration-level rows kept, same five columns, same admin-only encryption) · **IDs:** FR-DATA-34 (new), ADR-0015 (amended), RISK-17 (wording), data model · **Request:** the owner, 20 December: «ملف EXCEL DATA ده خلاص مش هيجي تاني واللي بيجي هو ملف TEMPLATE كل اسبوع اللي بيكمل علي اخر نسخة موجوده عندنا» · go-ahead after the review: «موافق».
- **Changed:** `web/tl_update_center.js`: the Facilitation listing needs only the SAP file; the calculation returns the de-duplicated five columns of an EXcel DATA it read as the base, the save step keeps it in `simph/state.json` (with `baseAt`) and says so; without EXcel DATA the saved base is used and the run says so; with neither, the run stops with what to do; the source's hint names the weekly Template.
- **Checks:** `server/test_simp_base.py` (6, new: the update centre's own worker code on made-up files, with EXcel DATA and with the saved base, gives the same figures); `server/test_dc_simpnames.py` (9, with `TL_TEST_DPSIMP=1`). Not checked: the save to and read from `simph` on the real platform (needs the admin key and GitHub), and real SAP and Template files.
- **First step for the owner:** one Facilitation update from the admin account with the last `EXcel DATA` (the folder on the PC that still holds it, or the file chosen with the others) to save the base; after that the SAP file and the week's Template from any device.

## CR-2026-435 · «ملفات من أي جهاز»: sources without chosen files in one plain line; Facilitation names the missing file (app 202612202005, released with CR-2026-437)
- **Date:** 2026-12-20 · **Class:** Minor (display only) · **IDs:** FR-DATA-33 (new) · **Request:** the owner, 20 December, after dropping his two Facilitation files: every other source showed «مش موجود في الملفات» in red, as if something was wrong.
- **Changed:** `web/tl_update_center.js`: with files chosen from any device, a source with no chosen file is no longer drawn as a red row; one plain line under the list counts them («… مصدر تاني مش ضمن الملفات اللي اخترتها المرة دي، فمش هيتحدّثوا. ده عادي.»). When Facilitation lacks a file, it now says which one («ملف ناقص»: the SAP file, or EXcel DATA, noting that Template_1_10 is another file) instead of «مش قادر أقرا الملف»; the owner's screenshot had the SAP file and Template_1_10 without EXcel DATA.
- **Checks:** `server/test_dc_simpnames.py` (8): with the SAP file and Template_1_10 only, Facilitation reads «ملف ناقص» naming EXcel DATA; as the admin, the two Facilitation files with names written differently give «✅ فيه تحديث» for Facilitation, no red row, one line for the 6 other sources; no page errors.

## CR-2026-434 · Facilitation files with different names, from any device (app 202612201915)
- **Date:** 2026-12-20 · **Class:** Minor (how chosen files are recognised; no data, key or schema change) · **IDs:** FR-DATA-32 (new) · **Request:** the owner, 20 December, updating Facilitation from another device: one of his two usual files had a different name, was not read, and «التسهيلات الضريبية» was not among the kinds to pick.
- **Cause:** with «ملفات من أي جهاز» the Facilitation files were known only by their exact names (the folder mode already allowed near names since CR-2026-429), and the list of kinds for an unknown file had no Facilitation entry.
- **Changed:** `web/tl_update_center.js`: a SAP file is known by its words written differently and takes its expected name with the date in its name (a date box lets it be changed); a name close to «EXcel DATA» or «income_districts» is placed as that file and asked about in «فحص الملفات»; the kind list offers «التسهيلات: ملف ساب / ملف اكسيل / income_districts / التقرير الأسبوعي»; the kind picked is kept for that name in the platform's dictionary.
- **Checks:** `server/test_dc_simpnames.py` (5, new); `server/test_dc_shape.py` (15), `server/test_dc_ux.py` (16), `server/test_datacenter.py` (28; one step failed once on timing and passed on the rerun, and passes without this change), `tools/test_shape.js` (23). Not checked: a full Facilitation update from dropped files (the test files are not real SAP files).

## CR-2026-433 · The platform on the office network, over HTTPS, opened from the panel (ADR-0041; no app change)
- **Date:** 2026-12-20 · **Class:** Architectural (trust boundary: the internal server answers beyond the PC itself; owner's go-ahead «عنوان جوه الشبكة», then «انشر») · **IDs:** ADR-0041 (new), ADR-0027, ADR-0028, ADR-0034, RISK-50 (new) · **Source:** owner's request: colleagues on the same network open the platform from his PC, with no change by the IT team.
- **Why HTTPS:** the platform decrypts in the browser, which browsers allow only on a secure address; a plain port on the network would open the page and decrypt nothing.
- **Changed:** `server/lan-https.js` (new): with `"lan": true` the server also answers over HTTPS on port 8443 (`lanPort`), one listener per private address of the PC (10/8, 172.16/12, 192.168/16), never every interface; a self-signed ECDSA P-256 certificate for the PC's name and addresses is made on the PC with the standard library, kept in `private\lan-cert.json` locked like the PC's other secrets, and made again when an address is missing from it or 30 days before its end; where it is open is written to `logs\lan.json` (addresses, port, fingerprint; nothing secret). `server/taxlens-server.js`: starts it after its own door, never on a read-only copy; a request through it is treated as from outside whatever its `Host` or forwarding headers say, and its address for the sign-in limits is the connection's own. `server/control.js`, `server/control.html`: «الإنترنت والأمان» → «شبكة المكتب» with «افتح على شبكة المكتب» and «اقفله» (each asks first, writes the switch, restarts the server), the address to give out and the start of the fingerprint; the emergency lock closes it.
- **Not changed:** keys, encryption, accounts and permissions; the first door (`127.0.0.1:8787`); the panel's door (never on the network); the Tailscale address; the platform itself.
- **Reaches the PC** as a server-programs update (ADR-0039): «حدّث السيرفر» in the panel; the door stays closed until the owner opens it.
- **Checks:** `server/test_lan.py` `fails []` (32 checks on a made-up site with throwaway accounts, 127.0.0.7 standing in for an office address: closed unless switched on; that address only; a client that trusts exactly this certificate connects with the address checked and one that does not is refused; openssl reads it as a P-256 server certificate that is not an authority; no page over plain HTTP; data and writes refused without a session, also with a `Host` line naming the PC; the panel's paths not there; in a browser the page is a secure context, a wrong password stays out, the made-up admin signs in and the data opens, the cookie is Secure/HttpOnly/SameSite=Strict, sign-out closes; a restart keeps the certificate; off and read-only open nothing); `server/test_control.py` `fails []` (the switch asks first, opens, shows the address and fingerprint, the emergency lock closes it; with no sign-in gate the door answers 503); `server/test_gate.py` `fails []`; `server/test_server.py` `fails []` on a fresh made-up site. One run of `test_control.py` timed out at its restart step, with and without this change; later runs passed.
- **Known:** each device is warned once that the certificate is not trusted; until a device trusts it the browser refuses the offline helper there (one console line), the page works. **Not run:** Windows (the firewall's question, the certificate's lock by Windows data protection), a real office network (client isolation, IT firewall policy), phones.

## CR-2026-433 · Transactions: the «الوظائف الجديدة» tab renamed «حجز المواعيد» (app 202612201735)
- **Date:** 2026-12-20 · **Class:** Minor (a label; the tab's id `appts`, its permission `tab:tsrf:appts` and its data are unchanged, so users' tab permissions carry over) · **IDs:** none changed · **Request:** the owner, 20 December: «في منصة التصرفات تبويب الوظائف الجديدة هيبقى اسمه حجز المواعيد» · «عدلها وانشر».
- **Changed:** `web/index.html` (the tab), `web/tsrf_appts.js` (the empty-state heading), `web/tl_perm.js` (the name in the permissions editor), `web/tl_lens_plat.js` (the lens list, which finds the tab by its name), `web/report_tsrf.js` (the report slide: «حجز المواعيد» · «في وحدات التصرفات»), `web/tl_en2.js` (English: «Appointment booking»).
- **Checks:** the platform walk (97 + 75 steps, 0 page errors, 0 CSP blocks); on a test site the tab reads «حجز المواعيد» and the old name is nowhere on the page but a source comment.

## CR-2026-432 · The admin screen's «مجموعة جديدة» form laid out clearly (app 202612201535)
- **Date:** 2026-12-20 · **Class:** Minor (admin screen layout only; no data, key or schema change) · **IDs:** FR-ADM-26 (amended) · **Request:** the owner, 20 December, with a screenshot of the form: «ايه اللخبطة دي».
- **Before:** the add-group fields sat in one grid; the long «مجموعة مركز بيانات» tick did not wrap, ran under the button and out of the card; the platform list showed even for a data-centre group, which takes none; the button said «إضافة مجموعة ونشر» but did not publish.
- **Changed:** `build/remote_admin.js`: «مجموعة جديدة» in its own block: name and code, then «نوعها» as a choice («بتشوف لوحات» or «مركز بيانات»), the platform list only for a dashboards group, a line for a data-centre group saying each member's platforms are set when the member is added, then «أضيف المجموعة» and «📥 أنشئ مجموعة «مركز البيانات» جاهزة».
- **Checks:** `server/test_dc_group.py` (18); the form looked at on a 1713-pixel and a 390-pixel screen, both kinds, nothing outside the card; the release's platform walk: see the release note.

## CR-2026-431 · The Data Centre: what's missing this period, new files noticed, first-visit tour, what changed, a guard that knows the usual moves, one-press undo (app 202612200150)
- **Date:** 2026-12-20 · **Class:** Major (new behaviour; new fields inside the platform's encrypted box and log; no key, no new trust, no top-level schema, no new host) · **IDs:** FR-DATA-28, FR-DATA-29, FR-DATA-30, FR-DATA-31 (new), data model, runbook §1a · **Request:** the owner, 20 December, after seven proposals: «اعمل التعديلات والخطوه ٧ هنسيبها دلوقتي» (direct connection to source systems left for later).
- **Changed:**
  - `web/tl_datacenter.js`: each card lists the platform's files and whether each was updated this period («ناقص 2 من 4»); a notice of new files in the device's remembered folder, with one button to ask for the browser's permission; a three-step tour on a data owner's first visit and «❓ جولة سريعة»; «اللي اتغيّر» in the update log; «⟲ تراجع عن آخر تحديث», which finds the kept copy whose log ends at the update before and publishes it after one confirmation.
  - `web/tl_update_center.js`: up to three biggest moves written in each log entry (`ch`); per table changed, rows and up to six totals for the last eight updates kept in `_m.hist`; the guard reads that history; the two weekly sources of the Transactions platform carry their own period; `peek()` reads the remembered folder without opening the dialog.
  - `web/tl_dguard.js`: `usual()` and `histRow()`; a warning about a large total change goes to a quiet list («في حدود المعتاد») when the table has made such moves before. Stops are never silenced.
- **Changed from what was proposed:** the guard's memory compares with earlier moves in the same direction, not with the whole spread, so a drop is never made usual by past rises. Undo goes back exactly one update, and only when that copy is kept; otherwise it opens the list of copies.
- **Checks:** `server/test_dc_ux.py` (new, 16, in a browser), `tools/test_dguard.js` (25), and again `tools/test_dfile.js` (32), `tools/test_dfile_server.js` (14), `tools/test_shape.js` (23), `server/test_dataowner.js` (30), `server/test_datacenter.py` (28), `server/test_dc_admin.py` (24), `server/test_dc_approval.py` (24), `server/test_dc_online.py` (14), `server/test_dc_group.py` (18), `server/test_dc_shape.py` (15), `server/test_dc_more.py` (13), `server/test_gate.py`, the platform walk (97 + 75 steps): see the release note. Not checked: the new-files notice with a real remembered folder (a folder handle cannot be made in a headless test); undo on the online edition (GitHub history) and after an admin vault publish; the owner's real files.

## CR-2026-430 · The Data Centre: try-out, backup owner, compliance record, guard limits, committee report, e-mail summary (app 202612200048)
- **Date:** 2026-12-20 · **Class:** Major (new fields inside `access.dc` and inside the platform's log; a new flag in the bundle that carries no key; one more use of the existing mail action) · **IDs:** FR-DATA-26, FR-DATA-27 (new), data model, runbook §1a · **Request:** the owner, 20 December: of ten further ideas «١ و٢ و٣ لا … هنعمل الباقي كله», then «كمل كل شغلك وانشر بعد ما تخلص أنا موافق».
- **Changed:**
  - `web/tl_update_center.js`: the try-out mode (stops before publishing, writes nothing); the guard takes the platform's limits; each log entry records late, guard warnings, guard stops before it, a publish past a stop, and sent again after a rejection.
  - `web/tl_dguard.js`: limits as options (`big`, `shrink`, `noDown`).
  - `web/tl_datacenter.js`: «🎓 جرّب من غير نشر»; the guard limits in «⚙ إعدادات المنصة»; «سجل الالتزام» per platform and per person; «📄 تقرير متابعة للجنة» (formal Arabic HTML, no figures); «✉ ابعت الملخص بالإيميل» for the admin through the existing mail action; a backup is told only when a platform is late.
  - `build/remote_admin.js`, `build/unlock.js`: «بديل» per data owner (`dalt`).
- **Changed from what was proposed:** the try-out runs on the user's own files instead of a practice platform with made-up data (a made-up file would be stopped by the guard against the real published figures and would not rehearse the user's real files). The e-mail summary is sent when the admin presses, not weekly by itself (a schedule would need a change to the owner's Apps Script deployment).
- **Checks:** `server/test_dc_more.py` (new, 13, in a browser), `tools/test_dguard.js` (18), and again `server/test_dc_admin.py` (24), `server/test_dc_approval.py` (24), `server/test_datacenter.py` (28), `server/test_dc_shape.py` (15), `server/test_dc_group.py` (18), `server/test_dc_online.py` (14), `server/test_gate.py`, the platform walk (97 + 75 steps): see the release note. Not checked: the e-mail summary against the real mail service (the test site has none); the «بديل» tick through a real users publish; real accounts and files.

## CR-2026-429 · File, sheet and column names written differently; a missing or a new column (app 202612200027)
- **Date:** 2026-12-20 · **Class:** Major (how source files are read; new fields inside the platform's encrypted box, no key, no top-level schema) · **IDs:** FR-DATA-24, FR-DATA-25 (new), RISK-49 (amended), data model, runbook §1a · **Request:** the owner, 20 December: «أوقات اسم الملف بيجي غلط أو اسم الشيت جوه الاكسيل غلط سواء حروف أو طريقة كتابة … ولو بيان زاد أو نقص عاوز ليه معالجة» («عمود أو خانة مش قيم أرقام»).
- **Before:** names were matched letter for letter; a different spelling stopped the update with a general message, and a column that disappeared or appeared was only noticed if the computing failed.
- **Changed:**
  - `web/tl_shape.js` (new): evening out of names, closest-name matching, inspection of a file's sheets and headings against the recorded shape, evening the names out inside the workbook, a wrapper around the Excel reader.
  - `web/tl_update_center.js`: «فحص الملفات قبل التحديث» before computing and «افحص الملفات بس»; guesses must be ticked; missing columns named with a decision; new columns reported and written in the update log; the confirmed maps applied while each source is computed, also inside the Facilitation worker; the recorded shape and the dictionary saved in `_m` at publish; folder and file names tolerant in the device-folder mode; in the dropped-files mode a remembered or close name, and an unknown Excel file recognised by its columns (to confirm); a file type picked by hand is remembered.
  - `web/tl_datacenter.js`: «قاموس المنصة» in each card, with «امسح» for the admin. `web/etl_tsrf_daily.js`: the expected headings exposed for the built-in shape.
- **Limits:** Excel and CSV only; PDF and PowerPoint reports are read from the page layout (file names only). The Facilitation and registration files get their column check from the second update on (their shape is recorded at the first). A new column is not shown on dashboards by itself.
- **Checks:** `tools/test_shape.js` (new, 23), `server/test_dc_shape.py` (new, 15, in a browser with Excel files made in the page: guesses confirmed, published, remembered, missing columns, missing sheet, the dictionary listed), `server/test_datacenter.py` (28), `server/test_dc_approval.py` (24), `server/test_dc_online.py` (14), `server/test_gate.py`, the platform walk (97 + 75 steps): see the release note. Not checked: the owner's real weekly files (only made-up files with the Transactions daily layout were used), the Facilitation worker with real SAP files, the device-folder mode in a real browser folder.

## CR-2026-428 · A «مركز البيانات» work group in the admin screen (app 202612192252)
- **Date:** 2026-12-19 · **Class:** Minor (admin screen; one optional mark inside `access.groups`, no key, no new trust) · **IDs:** FR-ADM-26 (new), data model, runbook §1a · **Request:** the owner, 19 December: «عاوز اعمل مجموعة عمل جديدة اسمها مركز البيانات … متخصصة في تحديث البيانات فقط واقدر وانا ادمن … احط صلاحيات المستخدم هيعمل تحديث لانهي منظومة فقط او كل المنظومات».
- **Before:** a group needed at least one dashboard platform, so a group of updaters only could not be made; the data owner role was set user by user under any group.
- **Changed:** `build/remote_admin.js`: the groups card makes a data-centre group (the shortcut «📥 أنشئ مجموعة «مركز البيانات»», or the tick «مجموعة مركز بيانات» when adding a group); such a group is listed as «مركز بيانات (تحديث البيانات بس)»; a member's editor shows only the platforms to update with «كل المنصات», and refuses none; adding a user to the group opens that editor; moving a user in clears the dashboards choice. `build/build_single.js`: the mark is kept in the test build.
- **Checks:** `server/test_dc_group.py` (new, 18, in a browser with GitHub stood in for), `server/test_dc_admin.py` (24), `server/test_datacenter.py` (28), `server/test_dc_approval.py` (24), `server/test_gate.py`, the platform walk (97 + 75 steps): see the release note. Not checked: the owner's real accounts.

## CR-2026-427 · The Data Centre: expected day, optional approval, guide, notices (app 202612192203, server)
- **Date:** 2026-12-19 · **Class:** Architectural (a second signature that readers require; new fields inside `access`) · **IDs:** ADR-0040 (second amendment), FR-DATA-20 to FR-DATA-23 (new), RISK-49 (amended), data model, runbook §1a · **Request:** the owner, 19 December: «كمل» (the remaining items of the approved plan).
- **Changed (app):** `web/tl_dfile.js` (the approval signature and its check; the waiting place; approve, reject; a data owner's publish waits where approval is on, an admin's is self-approved; approving refused when something newer exists); `web/tl_datacenter.js` (settings per platform for the admin; the state from the expected day; «⏳ تحديث مستني الاعتماد», «راجع واعتمد» with published against waiting, approve, reject with a reason; the rejection shown to its writer; «دليل التحديث» with file hints and the admin's note; notices and the count on the home button); `web/tl_update_center.js` (a hint per source; the message when an update waits); `build/remote_admin.js` («معتمِد» per data owner; `a`/`ap` marks in `access.writers`; `access.dc` kept at a users publish); `web/tl_home2.js` (the button's count).
- **Changed (server):** `server/dfile-verify.js` and `server/taxlens-server.js` (the same approval rule before taking a platform's data file; the waiting place: a signed file or the empty place only); `server/sync-from-github.js` (a waiting update that exists only on the server is kept). `build/build_single.js`, `server/make_test_site.sh`: an approval test site (`TL_TEST_APPR=1`).
- **Changed (published data):** `data/<platform>.pending.json` reserved as empty places (no figures).
- **Not done, by decision:** release of a waiting update by time (it would let its writer bypass approval); export steps from the source systems in the guide (not known to the builder; the admin's note is for them); e-mail or phone notices.
- **Checks:** `server/test_dc_approval.py` (new, 24, in a browser: data owner, approver, admin, reader), `tools/test_dfile.js` (32), `tools/test_dfile_server.js` (14), `tools/test_dguard.js` (14), `server/test_dataowner.js` (30), `server/test_datacenter.py` (28), `server/test_dc_admin.py` (24), `server/test_dc_online.py` (14), `server/test_gate.py`, `server/test_server.py`, the platform walk (97 + 75 steps): see the release note. Not checked: real accounts and real weekly files, the owner's PC and tablets, a waiting update on the live online edition.

## CR-2026-426 · The Data Centre button was not visible on the home page (app 202612192139)
- **Date:** 2026-12-19 · **Class:** Minor (fix) · **IDs:** FR-DATA-16 · **Request:** the owner, 19 December: «انا دخلت من حسابي fouad ومالقتش مركز البيانات».
- **Cause:** CR-2026-424 added «📥 مركز البيانات» to the old row of home actions (`#tl-acts`), which the current home design hides; the home page draws its own actions (`web/tl_home2.js`). The screen was reachable only for a data owner without dashboards (it opens by itself). The checks opened the screen from code, not through the button, so they did not see it.
- **Changed:** `web/tl_home2.js` draws the button with the home actions, for an admin and for a data owner; `web/tl_datacenter.js` no longer adds it to the hidden row.
- **Checks:** `server/test_datacenter.py` (28) now waits for the button, requires it to be visible and opens the screen by pressing it; `server/test_dc_admin.py` (21), `server/test_dc_online.py` (14), the platform walk (97 + 75 steps): no failure.

## CR-2026-425 · The Data Centre on the online edition (app 202612192106, server)
- **Date:** 2026-12-19 · **Class:** Architectural (the GitHub token reaches a new kind of user) · **IDs:** ADR-0040 (amended), FR-DATA-19 (new), RISK-47 (amended), data model, runbook §1a · **Request:** the owner, 19 December: «انشر وكمل ونفس اللي بنعمله ده هنعمله على GitHub علشان لو هستخدم النسخة الأونلاين كمان»; of three ways offered he chose the GitHub token in the data owner's account, per user.
- **Changed (app):** `build/remote_admin.js` (the switch «يحدّث من النسخة الأونلاين كمان» per data owner, `dgh`; the token in that bundle, never the vault key; «(أونلاين)» in the users table); `web/tl_dfile.js` (data files read on the online edition from GitHub, with the session's token when it has one; `v:0` = reserved empty place; publish to GitHub in one commit when the session holds a token, else to the internal server; the new number above both copies; a signed-in session asks only for its platforms); `web/tl_update_center.js` (a session that cannot sign the vault uses the data-file path with or without a token; side files through GitHub when it has one); `web/tl_datacenter.js` (update and «رجّع نسخة سابقة» online, earlier copies from the file's history on GitHub); `build/unlock.js` (a token without the vault key is not the old «upload» right).
- **Changed (server):** `server/taxlens-server.js`: the data file already held counts against a new one only when it is itself correctly signed.
- **Changed (published data):** `data/tsrf.json`, `data/reta.json`, `data/simp.json`, `data/pay.json` reserved as `{"v":0,"p":…}` so readers' requests are not 404; they hold no figures.
- **Checks:** `server/test_dc_online.py` (new, 14, GitHub stood in for by an in-memory repository), `server/test_dc_admin.py` (now 21: the switch, the token in the bundle, a publish from the server reaching GitHub and the server), `server/test_datacenter.py` (27), `server/test_dataowner.js` (21), `tools/test_dfile.js` (21), `tools/test_dfile_server.js` (9), `tools/test_dguard.js` (14), `server/test_gate.py`, `server/test_server.py`, the platform walk (97 + 75 steps): no failure. Not checked: a real data owner account on the live portal with the real token (needs the owner to give the role and publish users), a real weekly file, the PC and tablets.

## CR-2026-424 · The Data Centre: data owners, signed platform data files, the guard (app 202612192050, server)
- **Date:** 2026-12-19 · **Class:** Architectural (a new role and key, a new published file, a new write rule on the internal server; rule 1 reworded) · **IDs:** ADR-0040 (new), FR-DATA-13 to FR-DATA-18 (new), RISK-47, RISK-48, RISK-49 (new), data model, runbook §1a, CLAUDE.md rule 1 · **Request:** the owner, 19 December: a full platform for data updates with its own users whose only role is updating, decentralised; then «المسؤول هيشوف المركز بس، الاعتماد اختياري، موافق إن المواد الخام تكون في جهاز مسؤول البيانات، موافق على كله» and «مش عاوز Supabase … من السيرفر المحلي».
- **Changed (app):**
  - `web/tl_dfile.js` (new): the signed platform data file (sign, verify, the reader's overlay with the number and date checks, publish), the time written on a vault box that a publish changed, and taking newer data files into the vault before any vault publish.
  - `web/tl_dguard.js` (new): the guard's profile of a table (CSV or JSON) and its stop and warning rules.
  - `web/tl_datacenter.js` (new): «مركز البيانات»: state per platform, log, needed files, update, «رجّع نسخة سابقة».
  - `web/tl_update_center.js`: data owner mode (no GitHub token: reads from the internal server, publishes the signed file, writes side files there), «قبل وبعد» and the guard before every publish for everyone, the update log `_m` inside the platform box, sources limited to the user's platforms.
  - `build/unlock.js`: the overlay at sign-in and at the two-minute refresh; `dp`, `dk`, `ds` read from the bundle into memory; `_m` kept out of the dashboard tables. `web/tl_idx.js`, `web/tl_seal.js`: the Facilitation index keys also from `dk`.
  - `build/remote_admin.js`: «📥 مسؤول بيانات» per platform in the user editor and the users table; `dk`, `dp`, `ds` in bundles; `access.writers` and `access.dw` at user publish; a personal signing key made once per writer and kept in the sealed directory. `build/build_single.js`: the same for the test site.
- **Changed (server):** `server/dfile-verify.js` (new: the server's check, same signed text as the app); `server/taxlens-server.js` (the `data` folder; a data owner writes only their platform's data file and side folders and deletes nothing; a data file must verify and carry a higher number; `/api/data-history`; `/api/me` returns `dp`); `server/sync-from-github.js` (the `data` folder; a platform whose data file here is newer than GitHub's is kept); `server/portable.js`, `server/tablet-code.js`, `.github/workflows/tablet-code.yml` (the new file and folder travel with the copy and the tablet's programs); `server/make_test_site.sh` (a data owner account).
- **Not in this change (next steps of the same plan):** optional approval by a second person, notifications, expected dates set per platform, per-platform guides, filling and checking the side-file hashes (`f`), the Facilitation history for data owners.
- **Checks:** `tools/test_dfile.js` (21), `tools/test_dfile_server.js` (9), `tools/test_dguard.js` (14), `server/test_dataowner.js` (21), `server/test_datacenter.py` (27, in a browser on the test site: data owner, reader, a changed file, the guard, going back, the admin), `server/test_dc_admin.py` (16, the admin gives the role and publishes users with GitHub stood in for): no failure. `tools/run_all_tests.sh --quick`: see the release note below. Not checked: anything on the real PC or tablets, a real weekly file through a data owner's account, the Facilitation side files written by a data owner.

## CR-2026-423 · The PC's server programs updated with one press (server, release workflow)
- **Date:** 2026-12-19 · **Class:** Architectural (a new key per PC, a new published bundle, a new workflow) · **IDs:** ADR-0039 (new), RISK-46 (new), data model · **Request:** workflow review of 19 December: copying server files to the PC by hand made every server change wait for a session that can reach the PC; «أبدا».
- **Changed:**
  - `server/server-update.js` (new): `keygen` (the PC's RSA key, private half locked with the PC's secrets), `pack` (the workflow: bundle, lock, list), `check`, `apply` (signature, hashes, names; programs of before kept; `.part` writes), `rollback`, `watch` (programs of before back if the new panel does not answer in 90 s).
  - `server/control.js`, `server/control.html`: «فعّل التحديث بزرار» and the state on «التحديثات»; «فيه تحديث لبرامج السيرفر» with «حدّث السيرفر» on the first page; the update restarts the platform's server and the panel, with the watch; «فحص شامل» names a waiting update, a PC not turned on, a bad signature.
  - `server/sync-from-github.js`: the three files are part of the copy. `server/tablet-pack.js` and `server/android-app/make-assets.js`: never in a tablet package or the tablet app file.
  - `server/update-keys.json` (new, empty until the PC's key is added) and `.github/workflows/server-code.yml` (new): pack, sign, check against the start page's keys, publish.
- **Checks:** `server/test_srvupd.py` (new, 19 checks): no failure (no key, key made and locked, packed without config or tests, unreadable without the key, offered; refused for another key's signature, a changed bundle, another PC's bundle; applied with the programs of before kept and the config untouched; not offered again or when older; rolled back by hand; a panel that does not answer: back by itself in 91 s and started again; the log holds no key).
- **Not checked:** on the owner's PC (Windows data protection, the panel restarting itself there). Off until the PC's key is in `server/update-keys.json`.
- **Owner action, once:** «التحديثات» → «فعّل التحديث بزرار».
- **Docs:** ADR-0039, threat model RISK-46, architecture, data model, runbook, `updates.json`.

## CR-2026-422 · Pairing a tablet over the office network with the code only (server, tablet app)
- **Date:** 2026-12-19 · **Class:** Architectural (a trust boundary: the PC answers on the office network for a short window) · **IDs:** ADR-0038 (new), RISK-45 (new), ADR-0030, ADR-0031 · **Request:** in the workflow review of 19 December the owner was offered pairing by QR; he said he pairs each tablet once, in his office on the same network, and said «أبدا».
- **Changed from what was offered:** no QR. Reading a QR on the tablet needs a code-reading library and the camera inside the app file for a step done once per tablet; the tablet asks the network for the PC instead, and the owner types the same code as before. No file to carry.
- **Changed:**
  - `server/lan-pair.js` (new): the window (UDP 8796, TCP 8795; ten minutes, one tablet, the pairing file only, the proof closes it, twenty asks per address, logged by address) and the tablet's side (finds the PC, fetches, opens with the code, proves).
  - `server/tablet-pack.js`: `pair-lan` on the tablet; on the PC the pairing file of a tablet that has never answered (`lanFile`) and the proof check (`lanProofOk`).
  - `server/tablet-app.js`: `/ctl/pair-lan`. `server/tablet-code.js`: `lan-pair.js` is one of the tablet's programs.
  - `server/control.js`, `server/control.html`: a new pairing and «كود ربط جديد» open the window; the code box says what to press on the tablet, until when, and the PC's address; «اقفل النافذة»; `"lanPair": false` keeps it shut.
  - `server/android-app/java/.../SettingsActivity.java`: «اربط من شبكة المكتب (بالكود بس)» with the code and, only if needed, the PC's address.
  - `.github/workflows/tablet-code.yml`: watches `lan-pair.js`.
- **Checks:** `design/tablet-app/tests/t_lan.py` (new, 16 checks): no failure; here the tablet found the PC by itself. `server/test_control.py`: 2 new checks (the window opens with a new code, says what to press, closes from the box). The tablet app's Java compiles.
- **Not checked:** on the office Wi-Fi with the real tablet and PC (whether the network lets the question through; Windows's first-time network prompt).
- **Docs:** ADR-0038, threat model RISK-45, architecture, runbook, `updates.json`.

## CR-2026-421 · The drive fixes itself when both copies hold the work (server only)
- **Date:** 2026-12-19 · **Class:** Minor (the panel asks by itself; the fix brings files across first) · **IDs:** ADR-0035, ADR-0036 (unchanged decisions), RISK-43 · **Request:** workflow review of 19 December; «أبدا».
- **Changed:**
  - `server/portable.js`: `demote` first brings from the other copy what was done there while both held the work, as a handover does: published data newer there (never an older vault over a later one) and new or later source files; nothing removed, nothing newer here replaced. It reports how many files came.
  - `server/control.html`: when the drive is plugged in and both copies say they hold the work, the panel asks once «الهارد محتاج يتصلّح» with «صلّحه دلوقتي» and «بعدين»; the question goes away if it is fixed another way. `server/control.js` logs and returns the counts (no names).
- **Checks:** `t_portable.py`: 2 new checks (a source file and a recording made on the drive reach the PC, without replacing the PC's later file); `t_pvpanel.py`: 4 new checks (asks by itself, «بعدين» does not ask again for the same plugging, asks again next time, one press fixes it). Both no failure.
- **Docs:** runbook, `updates.json`.

## CR-2026-420 · «وصل لفين؟» after a publish (server only)
- **Date:** 2026-12-19 · **Class:** Minor (read-only, in the control panel) · **IDs:** ADR-0028 · **Request:** workflow review of 19 December; «أبدا». (420 had been reserved for lighter loading of the platform, which the owner was advised against after measuring: about 0.6 MB of 6.8 MB, only on the first open of a release, against changes in about 15 files.)
- **Changed:** `server/control.js` works out, for the newest data number and release, whether GitHub, this PC and each tablet have them (from the tablets' own answers), and since when it is on its way (kept in `logs\reach.json`); `server/control.html` shows it on the first page with «ابعت للتابلتات دلوقتي» for tablets still waiting, until all have it and then six hours as «وصل كله». Numbers, times and the names the owner gave the tablets only.
- **Checks:** `server/test_control.py`: 5 new checks (number 7 here: the PC ✓, GitHub unknown without a connection, each tablet still to get it; nothing secret in it; a tablet that answered with 7 is ✓; the strip with five chips and the send button). No failure.
- **Docs:** runbook, `updates.json`.

## CR-2026-419 · The tablet's programs updated inside the signed package (server, tablet app; one last app file)
- **Date:** 2026-12-19 · **Class:** Architectural (code signing and a new trust path for programs; a new published file; the release workflows) · **IDs:** ADR-0037 (new), ADR-0030 (amended), RISK-44 (new), data model · **Request:** in the review of 19 December the owner approved moving the tablet's programs into the package («أنا موافق علي كل المقترحات»), was told it needs one last app file, and said «تمام كمل».
- **Changed:**
  - `server/boot.js` (new, inside the app file only): the fixed starter of ADR-0037 (install from the waiting room, checks at every start, three early stops and the set is dropped).
  - `server/tablet-code.js` (new): the list of programs, its version from git, signature check, and `manifest` / `check` commands.
  - `server/tablet-pack.js`: a `code/<name>` path in the package (the PC's server folder there, `private/code-in/` on the tablet); the PC adds the list and the programs only for a tablet that said it takes them, with a list signed by a key of the start page, and only when its own programs are the listed ones (`codeState`); the answer carries `cap`, `cv`, `cb`; the history counts programs as their own kind.
  - `server/sync-from-github.js`: `tablet-code.json` and its `.sig` are part of the published copy.
  - `server/tablet-app.js`: its status says which programs run.
  - `server/control.js`, `server/control.html`: the tablet's card shows «برامجه: <version>»; «فحص شامل» names a PC whose programs are not the published ones, a list that fails its signature, and a tablet still on older programs.
  - `server/android-app/`: `make-assets.js` packs `boot.js`, `tablet-code.js`, `code.json` (version and list) and `code-keys.json` (the start page's public keys); `NodeRunner.java` starts `boot.js`.
  - `.github/workflows/tablet-code.yml` (new): on a change to one of the programs, writes, signs (release key), checks against the start page's keys and publishes `tablet-code.json` and `.sig`.
- **Checks:** `design/tablet-app/tests/t_code.py` (new, 27 checks): no failure. `tools/run_all_tests.sh --quick`: every test passed (the server and panel tests, `test_tablet`, every tablet, mail and drive test, `t_app` and `t_cycle` on the programs the new app file carries).
- **Not checked:** the new app file on a real tablet; the first signed list (it is made by the workflow on this push); the PC (not reachable today: its server files and the app file go there when it is back).
- **Owner action:** install the new `TaxLens.apk` on each tablet once, over the earlier one.
- **Docs:** ADR-0037, ADR-0030, threat model RISK-44, architecture, data model, runbook, `updates.json`.

## CR-2026-418 · «فحص شامل» in the server control panel (server only)
- **Date:** 2026-12-19 · **Class:** Minor (one read-only function of the control panel; no app, tablet-app, key, vault-schema or deployment change; no new outside address: the published vault's number is read from the same public address as `version.json`) · **IDs:** ADR-0028 (unchanged) · **Request:** after the full review of 19 December the owner approved every suggestion («أنا موافق علي كل المقترحات»), then «نفّذ وانشر».
- **Changed:**
  - `server/control.js`: `/api/health` (session only). It reads, and changes nothing: the server answering (or slow); the platform here against the published version; the signature of `app.html` and `app-v2.html` here against the keys of the start page here; the vault number here against the published one; the last automatic sync; each paired tablet's last answer, a failed sending, refused answers this week and pairings that do not open; whether this copy is the standby; free disk space; the age of the last backup; today's wrong sign-ins and failed saves. One line each in Arabic and English, problems first, each with the press that fixes it. Tablets are named by the name the owner gave them; no mailbox, password, key or code is in the answer. The panel log records `HEALTH bad=<n> warn=<n>`.
  - `server/control.html`: «فحص شامل» in the top bar opens the list; «افحص تاني» runs it again. Arabic and English.
- **Checks:** `server/test_control.py`: no failure; new checks: refused without a session, at least six lines, every line with a state and both languages, problems first, nothing secret in the answer, the tablets listed, the dialog opens from the top bar, sums up and closes. On a copy of the published site (published app, vault and start page, with the real version address): version, signature and data «ok» (202612151700, vault 33); one added byte in `app.html` turns the signature line to «bad».
- **Not checked:** on the owner's PC (Windows; free space is read with `fs.statfsSync` and left out where that Node has none).
- **Docs:** runbook (§7, control panel), `updates.json`.

## CR-2026-417 · Every local test with one command; the stale tests fixed (tests only)
- **Date:** 2026-12-19 · **Class:** Minor (test tools only; nothing the owner or a user runs changes) · **IDs:** RISK-06 (unchanged) · **Request:** the review of 19 December found tests that no longer ran by themselves; approved with the other suggestions.
- **Found:** `server/test_server.py` was written before the sign-in gate and read a 401 as a failure (the server was right: data needs a session); `server/test_gate.py` needed a build script that was never kept; `t_bio.py` ran on a page built on 13 December; `t_app.py` and `t_cycle.py` ran on programs taken from the 13 December app file, not on this repository; `t_cycle.py` needs `t_app.py` before it; `t_tablet.py` stops every test mail service on purpose, so `t_multi.py` after it found its second mailbox dead; `t_tabpage2.py` ran on an old panel and a stub that was never kept.
- **Changed:**
  - `tools/run_all_tests.sh` (new): the published copy (`verify_build.sh`, `check_docs.py`), the platform walk, the server and panel tests, then the tablet, mail and drive tests in the order they need, each on fresh made-up files and a fresh test mail service; a summary of passed and failed with a log for each. `--quick` leaves out the platform walk.
  - `server/make_test_site.sh` (new): the made-up signed site of `test_gate.py` and `test_server.py` (dummy data, two throwaway accounts, a signing key made for the run whose private half is deleted, the start page's keys replaced by its public half).
  - `server/test_server.py`: on that site, with the gate: data before sign-in is 401, a path outside the lists is 401 or 404.
  - `design/tablet-app/tests/make_bio.sh` (new): the page of `t_bio.py` from this repository. The emulated app of `t_app.py` and `t_cycle.py` is made by `server/android-app/make-assets.js` from this repository, so they test what the next app file would carry.
  - `t_tabpage2.py` removed (`server/test_control.py` covers «التابلتات»).
  - `t_cycle.py`: the vault number it expects is read from the copy it runs on (it was fixed at 23, the copy of 13 December).
- **Checks:** `tools/run_all_tests.sh` before the release: 19 passed; `t_cycle.py` failed only on the fixed number above and passes after the fix; `verify_build` and `check_docs` fail by design until this release is published (the source is one release ahead and FR-UX-72's anchor is not yet in the published app). The «Terminated» lines in its output are the test mail services being restarted.
- **Docs:** runbook §7, `design/tablet-app/tests/README.md`.

## CR-2026-416 · The greeting no longer covers another screen; the release walk opens admin and the studio (202612191730)
- **Date:** 2026-12-19 · **Class:** Minor (when an existing greeting shows; the release test; no key, encryption, vault or outside-service change) · **IDs:** FR-UX-72 (new), RISK-06 · **Found in the review of 19 December:** (1) the greeting after sign-in («أهلاً يا …») and the daily summary were drawn on a timer, so a user who opened a system or the admin screen in the first seconds had them over that screen until a press; (2) the release's platform walk looked for the admin entry by a label that is not on screen after the walk, recorded it as «skipped» and passed, so the admin screen and the studio were not opened before any release since the menu changed.
- **Changed:**
  - `web/tl_global.js`: the greeting and the summary show only while the home screen is showing; otherwise they wait for it (the greeting up to a minute, the summary up to 10 minutes) and are dropped after that.
  - `tools/ci_regress.py`: back to the home screen through the app's own «back», then admin and the studio through their own buttons; a button that is not found fails the walk instead of being skipped.
- **Checks (test build, dummy data, Chromium):** `tools/ci_test.sh`: both accounts, 97 and 75 steps, 0 page errors, 0 CSP blocks, no secret in storage; admin and studio opened in both. Sign in, open admin at once: no greeting over it for 16 s; back home: the greeting shows. Admin tabs and the four systems at phone (390) and tablet (1180) sizes: no page error, no sideways scroll.
- **Docs:** FR-UX-72, runbook §2, `updates.json`.

## CR-2026-415 · A new pairing code for a tablet that has not taken its pairing yet (server only)
- **Date:** 2026-12-17 · **Class:** Major (how a pairing's key and mailbox sign-in reach the tablet; the same file format and code as before, no new key, no app or tablet-app change) · **IDs:** ADR-0031 (amended), RISK-40 (amended) · **Request:** the owner paired «تابلت فؤاد», the code appeared, and he closed the screen before typing it into the tablet. Told that the way out was to unpair and pair again: «انا مش موافق ان دة يكون الحل اني افصل واعمل كل الاجرائات دي تاني».
- **Corrected on the way:** the first answer to him read an «ANSWER seq 18» line in the tablets' log as coming from the new tablet and said it was probably paired. That line was the older tablet answering a package sent two days before; the log line does not name the tablet. The new tablet had not answered.
- **Changed:**
  - `server/tablet-pack.js`: `pair-again --tablet <id>` writes a new pairing file for the same pairing under a new code, replacing the earlier file. Refused on a standby copy, for an unknown tablet, when the secrets do not open, and when the tablet has ever answered (`in-use`). Writing the file is now one function for both the first pairing and this one, and goes through a `.part` file.
  - `server/control.js`: `/api/tablet-pair-again`; the code is returned to the page only, and the log line carries the tablet's short id and the outcome.
  - `server/control.html`: «كود ربط جديد» on the card of a tablet that has never answered; it asks first, then shows the code in the same box as a first pairing. A pairing refused because the work is on the drive now says so and what to do (before, it said only «الربط ما اتعملش»). Arabic and English.
- **Checks:**
  - `t_multi.py`: no failure; 5 new checks (same tablet and file place with another code; the earlier code opens nothing; nothing for a tablet that is not there; refused once the tablet has answered; the log has the event and not the code). The second test mailbox server had to be started for this test; no product file is involved.
  - `server/test_control.py`: no failure; 5 new checks in the browser (the button only on the tablet that never answered; it asks first; the code and its title; three tablets before and after; the panel log has the order and not the code).
  - `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`, `t_portable.py` then `t_pvpanel.py`: no failure.
  - Not checked: on the owner's PC with his tablet.
- **Docs:** ADR-0031, threat model RISK-40, runbook, `updates.json`.

## CR-2026-414 · The panel no longer calls a slow server «واقف», and looks for drives less often (server only)
- **Date:** 2026-12-17 · **Class:** Minor (the panel's own check of the server and one timer in its page; no app, tablet app, key, vault-schema, outside-service or deployment change) · **IDs:** ADR-0028 (unchanged), ADR-0035 (unchanged) · **Request:** on the first real run from the drive on another computer: «كل شوية بيقولي السيرفر واقف» and «اللوحة مش بترد». Asked whether the platform itself opened at `127.0.0.1:8787`, the owner answered «ايوه».
- **Found:** the server was up. The panel asked for its status once, with 1.5 s to answer, and reported «واقف» on anything slower; from a USB drive on another computer the answer can take longer. Separately, CR-2026-413 made the panel look for drives every time its tab came back into view; with the platform now open in a second tab (CR-2026-411) that is every switch between the two, and each look starts PowerShell. The second is a likely cause of the panel feeling stuck, not a proven one: the drive's own logs have not been read yet.
- **Changed:**
  - `server/control.js`: the status call gets 2.5 s. When it gives nothing, a server this panel has already heard from counts as up while something still listens on its port, and the state says `slow`. A refused connection is «stopped» at once, as before.
  - `server/control.html`: the health strip says «شغال، بيرد ببطء» in that case. Drives are looked for when the tab comes back at most once a minute, and not at all from a drive away from its PC.
- **Checks:**
  - `server/test_control.py`: no failure; 2 new checks (the server process frozen with its port still open: the panel says up and slow, within a few seconds; once it answers again: up and not slow).
  - `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`, `t_portable.py` then `t_pvpanel.py`: no failure.
  - Not checked: on the other computer with the owner's drive. Why the panel did not answer there is still to be read from the drive's `logs\control-*.log` and `logs\server.log` when the drive is back.
- **Docs:** runbook, `updates.json`.

## CR-2026-413 · The portable drive with one button for each moment, and no password at every update (server only)
- **Date:** 2026-12-17 · **Class:** Architectural (one field added to the password copy of the store key; the owner approved it in so many words) · **IDs:** ADR-0036 (new), ADR-0035 (amended), RISK-43 (amended) · **Request:** «انا دلوقتي الخطوات دي كتير اوي وبتلغبط فيها عاوزك تسهلها وتبسطها اكتر بكتير», then the design was put to him with the fingerprint named as the part that needs his word, and «ابدا».
- **Changed:**
  - `server/secret-lock.js`: the password copy of the store key records `id`, a fingerprint of the key (HMAC-SHA256 under the key over a fixed label, 32 hex characters). `keyId()` and `passId()` read it; neither returns a secret.
  - `server/portable.js`: `prepare` with no password is accepted when the drive is already a copy whose fingerprint matches the PC's store key; the password file there is then left as it is. Otherwise it answers `need-pass`. A short password is refused as before.
  - `server/control.js`: the order `take` (prepare with the source files when a source folder is set, handover to the drive, eject), from the PC and only while it holds the work. The drive scan also says whether the panel runs from a drive.
  - `server/control.html`:
    - The drive page opens on one card: where the work is, one sentence, one button («خد الشغل على الهارد», «رجّع الشغل للجهاز» or «صلّح الهارد»). The rows and buttons of before, and the take-over button, are folded under «متقدم: كل خطوة بإيدك».
    - The first page says where the work is, with the same button, whenever it is not on this PC or two copies hold it. The drive's panel in the scene has the button too. The health strip's words for the drive are plain («موصّل وجاهز», «الشغل على الهارد», «محتاج يتصلّح»).
    - When the password is needed, the same form opens for it, without the source-files box.
    - The drives are looked for again when the panel's tab comes back into view. Arabic and English.
  - `server/README-CONTROL-AR.txt`: the drive section starts with the simple way.
- **Checks:**
  - `t_portable.py`: no failure; 8 new checks (the fingerprint is there and is not the key file's content; same key, updated with no password and the password file untouched; another fingerprint or none, `need-pass`; a short password refused; with the password the same fingerprint returns; a new password keeps it).
  - `t_pvpanel.py`: no failure; 15 new checks in the browser (the old rows folded and closed; the three buttons in their three states; the password form once when the drive has no fingerprint and nothing moved before it; the source files went along; the first page's line and button; what was published away comes back; then no password and the password file untouched; two copies fixed with one button; the log has the orders and no password).
  - `server/test_control.py`, `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`: no failure.
  - Not checked: on the owner's PC with his drive (Windows protection opening the key for the fingerprint, the real eject, the time the update takes with about 1.3 GB on the drive).
- **Docs:** ADR-0036, ADR-0035, architecture (the drive's row), threat model RISK-43, runbook, `updates.json`.

## CR-2026-412 · Two copies that both say active can be settled from the panel, and a take-over is refused while the active copy is in sight (server only)
- **Date:** 2026-12-16 · **Class:** Major (the one-active-copy rule of the portable server; no app, tablet app, key, vault-schema, outside-service or deployment change) · **IDs:** ADR-0035 (amended), RISK-43 (amended) · **Request:** found in the owner's control log, then «ماشي اعمله وحدث طريقة الشغل».
- **Found:** the owner made the drive the active copy, then tried to send to a tablet and to unpair it from the PC (refused: the PC was standby), then pressed «النسخة الشغالة ضاعت: اشتغل من دي» on the PC. The drive was not lost, so both copies now say active. The panel had no way out: «حدّث النسخة» shows only for a standby drive and the handover button only when the two roles differ; the alert named a button that was not there.
- **Changed:**
  - `server/portable.js`: `demote <me> <other>`: `<me>` must be active and of the same server; its tablets' package numbers move 1000 ahead (the same step as a take-over, now one function), then `<other>` becomes standby. Nothing on `<other>` is removed. Refused while a send is running.
  - `server/control.js`: the order `demote` (stops this copy's server for the moment, as a take-over does); a take-over is refused with `active-present` while an active copy is in sight.
  - `server/control.html`: «خلّي الهارد ده احتياطي» / «خلّي الجهاز الأساسي احتياطي» on the other copy's row when both say active (the main PC's row now shows in that case too); the alert names that button; messages for `demoted` and `active-present`; Arabic and English.
  - `server/README-CONTROL-AR.txt`: one item.
- **Checks:**
  - `t_portable.py`: no failure; 7 new checks (an active drive cannot be prepared over; demote refused for a folder that is not a copy and from a copy that is not active; the PC keeps the work, the drive is standby, the PC's numbering moves ahead; the tablet accepts the PC's next package; the drive can be updated again).
  - `t_pvpanel.py`: no failure; 7 new checks in the browser (take-over refused while the active drive is plugged in, with the message, and nothing changed; two active copies show the alert and the button and no «حدّث النسخة»; it asks to confirm; afterwards the drive is standby, can be updated, the alert is gone, this copy keeps the work; the log has both lines).
  - `server/test_control.py`, `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`: no failure.
  - Not checked: on the owner's PC with his drive.
- **Docs:** ADR-0035, threat model RISK-43, runbook, `updates.json`.

## CR-2026-411 · The platform opens beside the panel, and what is published goes with the work between the PC and the drive (server only)
- **Date:** 2026-12-16 · **Class:** Major (the portable server's handover and start, a link in the panel; no app, tablet app, key, vault-schema, outside-service or deployment change) · **IDs:** ADR-0035 (amended), RISK-43 (amended) · **Request:** «انا عاوز مع صفحة السيرفر يفتح كمان المنصة نفسها علشان اقدر اعمل تحديث واحط الملفات الجديدة للبيانات», then «تمام ابدا وانشر».
- **Review, and one proposal dropped:** the first review said data published from the drive never came back to the PC, and proposed that a standby copy refuse publishing. Both were wrong in part. Publishing goes to GitHub first and is then copied to the server it was made from (ADR-0027, D1), so the PC does get it at its next sync when it is online; and a refusal on a standby server would only have shown the red «اتنشر على GitHub، بس النسخة اللي على السيرفر الداخلي ما اتحدّثتش» warning while the publish went through. The refusal was built, tested, then removed before release. What stayed true: a handover brought no data across, so the PC was behind until its next sync, and never caught up offline; and new source files never came back at all.
- **Changed:**
  - `server/portable.js`:
    - Handover first copies the active copy's published data (the vault and the data folders, without `lib`) to the other copy, compared by content; keeps what it replaces under `backups\handover-<time>`; never puts an older vault over a later one; removes nothing. With the same vault on both, only new or later files go across. A failure here leaves the roles as they were (`data-failed`).
    - Handover copies new and later source files where both copies keep them; nothing is removed, a later file there stays.
    - «Start TAX Lens» opens the platform in the browser beside the panel once the server answers, and says so.
    - The drive's config no longer carries the PC's `rawSource`.
  - `server/control.html`: «افتح المنصة» at the top of the panel (a link to the server's own address on this computer, in a tab of its own; Arabic and English); the handover message says the data and source files moved; a message for `data-failed`.
  - `server/README-CONTROL-AR.txt`: the drive section.
- **Checks:**
  - `t_portable.py`: no failure; 14 new checks. Publish on the PC, handover, the drive has it; publish on the drive with its clock three hours behind and a file of the same size, handover back, the PC has it; nothing removed; what was replaced is in backups; release files untouched; same vault, only additions; a later vault is kept; source files both ways without removing or replacing a later file; the drive's config; «Start TAX Lens» prints the platform's address.
  - `t_pvpanel.py`, `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`: no failure. `server/test_control.py`: no failure, with a new check of the link.
  - Not checked: on the owner's PC and drive (the real data, about 260 MB published and 1 GB of source files; the browser opening from «Start TAX Lens» on Windows; a second computer; a real publish made from the drive).
- **Docs:** ADR-0035, threat model RISK-43, runbook, `updates.json`. The number: 410 was reserved on the board for this change, but the tablet app's change took it first without reserving, so this one became 411; its first docs commit (d72db81) still says 410.

## CR-2026-410 · Tablet app: the tablet lists only its own packages in its mailbox (new app file; no platform change)
- **Date:** 2026-12-16 · **Class:** Minor (fix; the tablet side of CR-2026-407; no key, encryption, vault-schema or trust-boundary change; no new outside address) · **IDs:** ADR-0030, ADR-0031 (unchanged) · **Source:** owner's report: the PC's package was in the mailbox, and «تحديث» on the tablet answered «ما قدرتش أوصل لصندوق البريد: read ECONNABORTED»; asked for the fix in the app file.
- **Likely cause (not confirmed on the device):** on its first read the tablet asked for every message in the mailbox and fetched each subject in turn; on a mailbox that already holds a lot of other mail the long session is cut by the device or the network. The tablet keeps its place, so repeated tries do get further.
- **Changed:** `server/tablet-pack.js` `tabletTick` passes `TAXLENS PKG <tablet id>` to `uidsAfter`, so only this tablet's packages are listed; the exact subject, the size limit and the pairing-key check on each package are unchanged. The PC side is unchanged by this entry.
- **App file:** `TaxLens.apk` built with `server/android-app/build.sh` from this source and the published copy 202612151700 (vault 33, 302 files), 229,898,447 bytes, version code 503216, signed with the app's existing key (certificate SHA-256 `546ecc66…051101b9`), so it installs over the earlier app and keeps the pairing. The key and its password file were copied from the owner's PC to the build workspace with his approval for the build only and erased there straight after; their contents were not opened or shown. Build tools checked against Google's published SHA-1 (NDK r27c, build-tools 35, platform 34) and the pinned SHA-256 of nodejs-mobile; a trial build with a throwaway key came first. The file was handed to the owner in the chat (a direct copy to the PC failed on its size).
- **Checks:** `design/tablet-app/tests/t_bigbox.py` `FAILS []` (a mailbox holding 600 other messages: the tablet reads and applies its package in 0.4 s, the PC reads its answer); `t_clean.py` `FAILS []` on a fresh test mailbox; the app file's `tablet-pack.js` is byte-identical to the source and loads; `apksigner verify` passes. Correction to CR-2026-407: the `t_gaps.py` failure noted there may have come from a test mailbox that was not fresh in this workspace (the test mail service's store outlived its restart), not from the code. Not run: the app on a real Android device or emulator, installing over the earlier app, Gmail itself.

## CR-2026-409 · The drive's "copy the source files" option follows the config file while the panel runs (server only)
- **Date:** 2026-12-16 · **Class:** Minor (one function of the control panel; no app, tablet app, key, vault-schema, outside-service or deployment change) · **IDs:** ADR-0035 (unchanged decision: raw files go on the drive only when the owner ticks the option) · **Request:** the owner prepared drive `E:` and asked whether the raw files were on it. They were not: the option never appeared, because `rawSource` was not in the PC's config, and nothing on the page said so. Then «اعمل كل المطلوب بنفسك».
- **Found:** the panel read `rawSource` once, when its program started. Setting it afterwards changed nothing until the panel's program was started again, and the panel has no button for that (closing the page leaves the program running).
- **Changed:**
  - `server/control.js`: `rawSource` is read from the config file at each drive scan and at each prepare. It counts only when it is a full path of a folder that is there; a ticked option whose folder has gone is refused with the existing "raw-failed" message instead of preparing without the files.
  - On the owner's PC, `rawSource` was added to `server\config.json` (the folder `TAX_Lens\local\Data Source`); the file is otherwise as it was. The config file is not in either repository.
  - `t_pvpanel.py`: five new checks, and the test can be run twice in a row.
- **Checks:**
  - `t_portable.py` then `t_pvpanel.py` (twice): no failure. New: no folder in the config, no option; a folder that is not there, no option; the folder set while the panel runs, the option appears with no restart; ticked, a made-up file in a folder with spaces in its name is on the drive under `raw`; nothing is added to the PC copy.
  - `server/test_control.py`: no failure.
  - The tests' own mail certificate had expired (made for two days); a new one was made for the test servers. No product file is involved.
  - Not checked: the copy of the real source files on the owner's PC and drive (about 1 GB in 412 files, under OneDrive). The owner runs it, because it needs the drive password, which is typed only by him.
- **Docs:** runbook, `updates.json`.

## CR-2026-408 · The server control panel redesigned: a live 3D scene, a page per section, light and dark, Arabic and English (server only)
- **Date:** 2026-12-15 · **Class:** Major (the panel's page and two static files it serves; no app, tablet app, key, vault-schema, outside-service or deployment change) · **IDs:** ADR-0028 (the panel, unchanged decisions), RISK-38 (one sentence added), integrations (one row added) · **Request:** «لوحة التحكم دي بالكامل محتاجة اعادة تصميم احترافي ويكون فيه 3D animations ويكون فيها تفاصيل». A first preview was judged cheap; the second was accepted («حلو»), then «اعمل منه نسخة فاتحة والنسخة الغامقة بزرار ... عربي وانجليزي بردة بزرار», then «كمل ونفذ وانشر». Preview: https://claude.ai/artifact/T56Uyh73RZWfGGBigxJVkv
- **Changed:**
  - `server/control.html`:
    - The panel's own logic is kept: the same elements with the same ids, the same orders, the same questions before an order that signs people out. What changed is the arrangement.
    - A side menu with one page per section («نظرة عامة», «التابلتات», «الهارد المحمول», «التحديثات», «الإنترنت والأمان», «النسخ الاحتياطية», «التشغيل», «السجل الحي»), also reachable by name after `#`.
    - A health strip: the server, the tablets, the portable drive, the secrets lock, the internet address.
    - «نظرة عامة» is a live scene (three.js r128, a file beside the panel) fed from the state the panel already asks for: the server, one device per paired tablet (built again when the list changes), the published release, the internet address, the portable drive. Lines pulse while something is really sent, an answer returns in green or red, and the lock ring turns amber when the secrets do not open. Picking a name moves the camera and shows that item's details; the server's restart, stop and start buttons are there. The old band's lines and pings call the scene.
    - Light and dark (one set of tokens for each), and Arabic or English: every Arabic string of the panel goes through one table (367 entries) plus the page's own texts; the choice is one word kept in the browser and a change reloads the page. Counts, "ago" and clock times have an English form.
    - Cairo is now a file beside the panel (it was used only when installed on the computer).
    - A slow computer: when most frames take too long the scene first drops its reflection and glow, then becomes a still picture drawn only when the state changes. With no WebGL it is a plain list of names. `prefers-reduced-motion` gives the still picture from the start.
  - `server/control.js`: serves three fixed files from its own folder (`/ctl-three.min.js`, `/ctl-cairo-arabic.woff2`, `/ctl-cairo-latin.woff2`), and the page policy gained `font-src 'self'`. Nothing else is served, and the policy is otherwise the same.
  - New `server/ctl-three.min.js` (the app's own `web/three_r128.min.js`), `server/ctl-cairo-arabic.woff2`, `server/ctl-cairo-latin.woff2` (Cairo, SIL OFL 1.1). `portable.js` copies the whole server folder, so a prepared drive gets them.
  - Tests: `server/test_control.py` reaches each section by its page, reads a running order in one look (the row lives about a second), and has new checks (below). `t_pvpanel.py` opens the drive page first.
- **Checks:**
  - `server/test_control.py`: no failure, three runs in a row. New checks: the policy and the three files (and that `control.js`, `config.json` and any other name are not served), eight pages and the menu, the health strip, seven names in the scene for three tablets, a tablet picked in the scene shows its details, light and dark, English (direction, title, the hub's line), no Arabic left on any of the eight English pages apart from the made-up tablet names and update titles, and back to Arabic. The old checks still hold: no console error, no outside request, no inline style attribute, no sideways scroll at 1440, 800 and 390.
  - `t_lock.py` then `t_lockpanel.py`, `t_clean.py` then `t_alerts.py`, `t_portable.py` then `t_pvpanel.py`: no failure.
  - The page was looked at in a browser with software WebGL: the overview in dark and light, in Arabic and English, the tablets page, a tablet picked, an order running.
  - Not checked: the panel on the owner's Windows PC (frame rate with its graphics card, the font, the real tablets and drive). `t_tabpage2.py` was not run: it looks for `.card` elements the panel has not had since the tablets became devices, so it was already out of date.
- **Docs:** runbook (the pages, the switches, the three files), threat model RISK-38, integrations, `updates.json`.

## CR-2026-407 · Tablets: the PC lists only a tablet's own answers in its mailbox; a round is stopped after ten minutes (no app change)
- **Date:** 2026-12-15 · **Class:** Minor (fix; no key, encryption, vault-schema, build or trust-boundary change; no new outside address) · **IDs:** ADR-0030, ADR-0031 (unchanged) · **Source:** owner's report («ببعت لتابلت وبقالي كتير اوي ومش بيبعت حاجة») after pairing a third tablet.
- **Seen on the PC:** the automatic round that started one minute after the new tablet was paired, and the owner's own send 19 minutes later, were both still running more than half an hour on (their marks in `private/sending`), with no line in the tablet log and no state file for the new tablet; no later round started, because the server starts a round only when the one before has ended, so the two earlier tablets were held too.
- **Likely cause (not confirmed on the real mailbox):** on its first read of a mailbox the PC asked for every message after number 0 and then fetched each one's subject in turn. On a mailbox that already holds years of other mail that is one request per message.
- **Changed:** `server/tablet-mail.js` `uidsAfter(last, subject)` adds `SUBJECT "<text>"` to the search when a subject is given; `server/tablet-pack.js` `readAnswers` passes `TAXLENS ACK <tablet id>`, so only this tablet's answers are listed (the exact subject is still checked, and an answer that does not open with the pairing key is still counted as refused). The tablet side is unchanged. `server/taxlens-server.js`: a tablet round still running after ten minutes (`tabletRoundMinutes`) is stopped with a line in the access log, so one mailbox cannot hold the other tablets.
- **Checks:** `design/tablet-app/tests/t_bigbox.py` (new) `FAILS []`: a tablet paired on a mailbox holding 600 other messages, first round 0.4 s here against 2.5 s for the copy before this change, the tablet's answer among the other mail is read; `t_clean.py` 15 ok, `FAILS []`; `server/test_hist.js` `fails []`. `t_gaps.py` fails one check («the other id's 420 are untouched») with and without this change in this workspace, so it is not from this change and is left to its owner. Not run: the rest of `t_tablet.py` after its 19th check (a fixture is not in this workspace), the ten-minute stop itself, Windows, the real mailbox.

## CR-2026-406 · The server on an encrypted external drive (server only)
- **Date:** 2026-12-15 · **Class:** Architectural (keys at rest, a second way to open the store key, deployment of the internal server; no app, tablet app, vault-schema or outside-service change) · **IDs:** ADR-0035 (new), RISK-43 (new), ADR-0034, RISK-42 · **Request:** «انزل ملفات المنظومة علي external HDD ويبقة متشفر ولما اوصله علي اي جهاز بمفتاح او ببسورد يفتح كانه سيرفر», choosing the drive himself; Windows Pro; the drive goes into his own machines only; the team works from the tablet copies, so no internet link from the drive. The plan was laid out on a whiteboard, and the owner said «حلو اوي ابدا». It was reserved as CR-2026-405 on the handoff board, but another chat used 405 for the panel's list of updates, so it is 406.
- **Changed:**
  - `server/secret-lock.js`: the same store key can also be opened with a drive password (`private/store-key.pass`, scrypt N=2^17, AES-256-GCM). The password comes from `TL_LOCK_PASS`, which «Start TAX Lens» sets in memory only. `--add-pass` adds or changes the password, only where the store key already opens. The status says why a lock does not open (`no-pass`, `wrong-pass`).
  - New `server/portable.js`:
    - `drives` lists the drives with their BitLocker state, read from the Windows shell with no administrator rights.
    - `prepare` refuses without BitLocker on and open, with a password under 12 characters, or off a drive. It copies the server, the published copy, the locked tablet folders and `node`, writes a config without the PC's folders, the role `standby`, and «Start/Stop TAX Lens». Raw files are copied only if asked.
    - `handover` moves the tablets' state and the published copy, then sets the roles.
    - `start` asks for the password with hidden input, three tries, and refuses while another server holds the ports. `stop` stops the copy and ejects the drive.
  - `server/tablet-pack.js`: a standby copy does not send, read answers, pair or unpair; the status carries `role`.
  - `server/control.js`: `/api/portable` (drives, prepare, handover with the server stopped meanwhile, eject) and `--stop-all`.
  - `server/control.html`: the section «الهارد المحمول»: the role line, the drive list, the prepare form (password twice), confirmations, and lock lines for a missing or wrong drive password.
  - `run-server.cmd` and `run-control.cmd` prefer a `node` beside the copy.
  - `README-CONTROL-AR.txt` has the steps in Arabic.
- **Independent review before release (fixed):** a handover could keep a stale state file of the same size written on a machine whose clock runs ahead (the tablet would then drop the next package), and could mix files of two releases; it did not wait for a send in progress; there was no way back if the active drive was lost; «Stop TAX Lens» on a drive stopped the PC's server running on the same machine; «Start TAX Lens» accepted any password on the PC, where Windows protection opens the key anyway; a path alone identified «the main PC». Each is fixed as described in ADR-0035 (items 4, 5, 6 and 8), and covered by the tests below. Also `taxlens-server.js` now records its process id in `logs\server-started.json`.
- **Checks:**
  - New `t_portable.py` 38/38 (with the review's cases: a stale same-size state from a clock 2 h ahead, an older release on the drive, a send in progress, a copy of another server, take-over after a lost drive with the tablet accepting the next package, a wrong password typed on the PC, stop leaving the PC's server running). Preparing is refused with BitLocker off, a short password, or a folder off any drive. The drive holds everything, with no password in the clear. On another Windows account the drive password opens the tablets; a wrong or missing password opens nothing and says why; off Windows the password alone opens them. A standby copy does not send or pair. Handover is refused while the server runs or from a standby copy. Handing over to the drive and back keeps the tablet's numbering (1 → 2 → next), with no new pairing. A password cannot be added without opening the store key.
  - New `t_pvpanel.py` 16/16: the role line, the take-over button on a standby copy only, the drive list and its buttons, form checks, a handover there and back in the browser, no page error, and the log with no password.
  - `start` and `stop` were run on Linux: a wrong password is refused, the right one starts both programs with the password in their environment only, and stop ends both.
  - The earlier tablet tests pass, with and without the test lock: `t_lock` 29/29, `t_lockpanel`, `t_gaps`, `t_clean`, `t_alerts`, `t_tablet` 43/43, `t_multi`. `server/test_control.py` (its start-file check now expects the process id) and `test_hist.js` pass.
  - **Not checked:** Windows itself (BitLocker state from the shell, eject, the start file, a portable `node` on another machine).

## CR-2026-405 · Control panel: the list of updates, and for each tablet what was sent and what it took (no app change)
- **Date:** 2026-12-15 · **Class:** Major (new panel section, a new public file of titles, more fields in each tablet's state file on the PC; no key, encryption, vault-schema, build or trust-boundary change; no new outside address) · **IDs:** ADR-0028, ADR-0030, ADR-0031, NFR-CONF (unchanged) · **Source:** owner's request («عاوز صفحة ادارة السيرفر يكون فيها ايه التحديثات» and «بعت كام تحديث وايه اللي اتاخد وايه لا»).
- **Problem:** the panel showed the last package and the last answer of each tablet only. What had been published, whether it had reached the PC and each tablet, and what became of the earlier packages could not be seen; a round that could not reach the mail service showed only as a line under the last try.
- **Changed:** `updates.json` (new, public, beside `version.json`): one plain Arabic line per change, newest first, with its change number, date, kind and, for a platform release, its version; titles only. `server/control.js` reads it at most every five minutes from the address the published version already comes from and keeps the last good answer in `logs/updates-cache.json`. `server/control.html`: «التحديثات» lists them; a platform release is marked as on the PC or not, and per tablet as received, not yet, or not answered, by comparing version numbers. `server/tablet-pack.js` keeps, per tablet, the last 40 packages in its state file (number, time, files, size, what kind of files, the version on the PC then) and marks each when its answer comes: taken, files missing, refused, or covered by a later answer; it also keeps the last round that could not reach the mailbox (addresses removed) until one does, and reports which kinds of files the tablet still lacks. Each tablet card shows «ناقصه N تحديثات للمنصة», what it still lacks, an alert when the PC cannot send to it, and the packages under «اللي اتبعتله: N · اتاخد N · لسه N». Packages from before this change appear only where still unanswered, by number.
- **Not changed:** what is sent, to whom, and how it is sealed; the tablet app (an older app file answers as before); the sync list; the panel's door and page policy.
- **Checks:** `server/test_control.py` `fails []` (made-up updates list served on this machine, three made-up tablets; list rows and marks, package marks and counts, the behind line, the send-failure alert, no sideways scroll at 390 px, the earlier checks unchanged); `server/test_hist.js` `fails []` (covered / taken / files missing / twice-answered / kept to 40 / a state from before the record). Not run here: the mail round tests in `design/tablet-app/tests/` (their mail service is not in this workspace), the panel on Windows, a real tablet.

## CR-2026-404 · Payroll: a group with every platform no longer gives it; the users page shows who holds it (202612151700)
- **Date:** 2026-12-15 · **Class:** Minor (who is offered a platform on the users page and at build; no key, encryption or vault-schema change; narrows ADR-0033) · **IDs:** FR-AUTH-10 (changed), FR-ADM-25 (new), ADR-0033 (amended), RISK-03 · **Source:** independent review of CR-2026-395. The owner's go-ahead was «كمل» after the finding and the proposed fix were shown.
- **Problem:** a «*» group counted payroll as one of its platforms. Its users, and the users page's pre-ticks when a group is chosen, therefore included payroll. Ticks saved before CR-2026-395 had done nothing, but since then they give the payroll key at the next rebuild of a bundle (for example rotating any platform's key), without a new decision.
- **Changed:** `build/remote_admin.js`: `groupPlats` leaves payroll out of «*» unless the group names it, and the super admin keeps it when his group is chosen again. A line above the users table names every active user other than the super admin who holds payroll, with «شيل المرتبات من دول»: a confirming second press, then the change waits in the draft for «نشر التغييرات». `build/build_single.js` leaves payroll out of «*» for anyone but the super admin, in the directory and in the bundles it writes. English in `web/tl_en5.js`.
- **Checks:** `pay_ticks.py` 16/16 on a local build with four test users (a «*»-group user gets tsrf, reta and simp but no payroll; a user named for payroll gets it; a tsrf-only user gets tsrf only; the super admin keeps payroll; the line names the one named user and not the super admin; confirm, then the line goes and one change waits; English; no page error). `pay_open.py` 3/3 with `CX_PAY=1`. `tools/ci_test.sh` 0 page errors. `reta_link.py` unchanged. **Not checked:** the real directory: how many real users hold payroll now shows on the owner's users page after this version.

## CR-2026-403 · Tablet mailbox clearing: gaps closed after review of CR-2026-397 (server only)
- **Date:** 2026-12-15 · **Class:** Minor (server code on the PC; no keys, app or vault change) · **IDs:** RISK-40 · **Source:** independent review of CR-2026-397; the owner's go-ahead was «كمل».
- **Changed:** `server/tablet-pack.js`: the clearing searches for this tablet's own subjects (`TAXLENS PKG|ACK <id8>`), oldest first, 400 per round, and only records «done up to this number» once every match was looked at. Before, a flood of 420 forged `TAXLENS` subjects left our messages in the box for good. Refused answers are logged with their times, and the status gives `refusedWeek`. `server/tablet-mail.js`: no plain `EXPUNGE` fallback; on a server without `UID EXPUNGE` our messages stay marked deleted, and nothing else in the mailbox is expunged. `server/control.html`: the refused-answers alert counts the last 7 days.
- **Checks:** new `t_gaps.py` 12/12 (on the previous code the flood and the over-400 cases fail); `t_clean.py` 16/16, `t_alerts.py` 6/6 (its state reset now clears the weekly log), `t_tablet.py` 43/43, `t_multi.py` pass. **Not checked:** Gmail itself.

## CR-2026-402 · Tablets: the pairing keys and mailbox passwords are kept locked on the PC (server only)
- **Date:** 2026-12-15 · **Class:** Architectural (keys at rest on the PC; no app, tablet, vault or outside-service change) · **IDs:** ADR-0034, RISK-42 (new), RISK-40 · **Request:** tablet map proposal 6; the owner chose it: «قفل الاسرار الاول وبعدين المراجعه». The number was reserved as 400 on the handoff board; 400 and 401 were then used by other chats, so it is 402.
- **Changed:** new `server/secret-lock.js`: a random store key, kept by Windows data protection (DPAPI, CurrentUser) in `private\store-key.dpapi` and reached through Windows PowerShell, locks each tablet's `pair.json` and `mail.json` (AES-256-GCM, bound to its folder). `server/tablet-pack.js` reads and writes those two files through it on the PC only; old plain files are locked the first time they are read; pairing answers `lock-failed` and keeps nothing if DPAPI fails; the status carries `lock` and `unreadable`, and a tablet whose files do not open keeps its folder name as id. `server/control.html`: a line under «التابلتات» on the lock, an alert on each tablet that does not open (not counted as lit), and the `lock-failed` message. `node secret-lock.js --check` proves the lock on a machine. `android-app/make-assets.js` carries the new file for the next APK (no lock on the tablet).
- **Independent review before release (fixed):** two processes starting together (the panel and the server round) could each make a store key, and the files one of them locked then never opened again (reproduced, and fixed: the key file is created only if absent, by hard link or exclusive create, and every process uses the key on disk; a missing key is never replaced while locked files exist). The panel advised unpairing (which deletes the pairing) even when only Windows protection was failing for the moment: the status now says `lockErr: key` or `file`, and the advice differs. PowerShell's limit is 15 s. Other findings from the same review (CR-2026-395 payroll ticks, CR-2026-397 minor gaps) are noted on the handoff board, not changed here.
- **Checks:** `t_lock.py` 29/29 (locked files, no password or mailbox in the clear under `private/`, a full round, old files locked on first read, a file moved between tablets refused, another account: nothing opens and nothing is written in the clear, DPAPI failing: pairing refused with no folder left, a missing key never replaced, four processes racing on first run end with one key and every pairing open (the same race on the previous code lost all three test pairings), no lock off Windows); `t_lockpanel.py` 8/8 (panel line, alerts, no password on the page); `t_tablet.py` 43/43, `t_multi.py`, `t_clean.py` 16/16 and `t_alerts.py` 6/6 both without a lock and with the test lock; `server/test_control.py` PASS. DPAPI stands in as `TL_LOCK_TEST` here. **Not checked:** Windows itself (PowerShell and DPAPI on the owner's PC: the PC was not reachable); the first read on the PC locking the two real pairings.
- **After the files are copied to the PC:** restart the control panel once; then `node server\secret-lock.js --check` there.

## CR-2026-401 · The Termux tablet copy removed (owner's decision; no app change)
- **Date:** 2026-12-15 · **Class:** Minor (removes install scripts that nothing running uses) · **IDs:** ADR-0029 (superseded by ADR-0030), RISK-39
- **Request:** «Termux أنا قفلت الطريقه وعملت طريقه تانيه فإنسي الفكره دي خالص وشيلها من عندنا» — the owner uses the tablet app (ADR-0030) instead.
- **Removed:** `server/android/` (install, start, stop, sync, boot and pack scripts, Arabic guide); the runbook section, the Termux row in integrations and the Termux row in the deployment table.
- **Kept, because the tablet app runs on it:** the server's `readOnly` mode, the sync's vault signature check and `vaultOk` (used by `tablet-pack.js`), and the vault's public key, moved from `server/android/config.android.json` to `server/vault-public-key.json` (`android-app/make-assets.js` and `test_tablet.py` read it there). Comments that named the Termux copy now name the tablet app. ADR-0029 is marked superseded, not deleted; RISK-39 now names the tablet app.
- **Checks:** `server/test_tablet.py` PASS on a full copy with no outside connection (sign-in screen, 20 libraries with SRI on the device, publish and delete 403, other host and proxy 403, sync refused without a key and with a wrong key); the moved key verifies the live vault; every changed program passes `node --check`. The tablet app itself was not rebuilt.

## CR-2026-400 · docs-check no longer fails on the first commit of every release (tools only)
- **Date:** 2026-12-15 · **Class:** Minor (CI check script only; no app, keys, vault schema or outside service) · **Owner's request:** go-ahead «انشره» after the cause and the fix were shown.
- **Cause:** a release is two commits (the signed app, then `version.json` pinning it). The check required `var MY` in `app.html` and `app-v2.html` to equal `version.json`, so the app commit always failed and the `version.json` commit passed, which sent a failure mail for every release.
- **Changed (`tools/check_docs.py`):** the version rule now fails only when `version.json` points to a newer version than the app, or when `app.html` and `app-v2.html` differ, or when an app file has no `var MY`. An app one release ahead of `version.json` is a warning. Versions are compared as numbers.
- **Checks:** run on main and on nine past release commits (Dec 11 and Dec 14): every app commit now passes with a warning, every `version.json` commit passes, and the real failure in a06a802 (FR-ADM-24 anchor) still fails. Edge cases on a copy: `version.json` ahead fails, mismatched app files fail, a version that gains a digit compares correctly.
- **IDs:** none (tooling).

## CR-2026-399 · The payroll story: narrated and cut in shots; its chapter back in the leadership story (202612142332)
- **Date:** 2026-12-14 · **Class:** Major (story content and drawing; no keys, no encryption, no vault key, no outside service) · **Owner's request:** after CR-2026-396 the owner asked to start on the deferred items («ابدا فيهم»), put the real-estate tax cut aside («مش هنعمل فيديوها للعقارية دلوقتي»), and between a narrated and a silent payroll cut said «اعمل الاحلي والاصح». Go-ahead «انشر» after the twelve narration lines and a preview video of the test copy.
- **Narration (`web/tl_story.js`, FR-STORY-20):** the payroll scenes had no narration; each now has one line built from the figures its own scene shows. The admin's own opening and closing lines still replace the defaults. No figure is new and no calculation changed.
- **Shots (`web/tl_cx.js`):** `SHOTS.pay` (nine shots), `mkDataPay` (the figures of the scenes themselves; the model's weeks only for the stage's axis), the payroll block of `film()`. The tax regions are ranked bars with the map as background, and the story closes on its three closing figures instead of «مصر بتنوّر», because payroll data is not by governorate. The on-screen title of the regions shot is «المناطق اللي فيها أكبر فرصة».
- **Leadership story:** the payroll chapter is back in the Arabic story (11 scenes). In English and French it is left out, because the payroll story exists in Arabic only; the closing lights stay on a stage that has them.
- **Voice:** nothing is recorded by this change. The payroll scenes and the payroll chapter of the leadership story are new texts for the recorder (about 23 short scenes); until they are recorded each scene shows its line in the lower bar.
- **Checks (local synthetic build, Chromium):** `order_walk.py pay` and `tsrf`, `sheet.py pay` (12 scenes, every shot built), the payroll chapter drawn inside the leadership story, `story_one.py`, `cx_de.py` 31 of 31, `cx_lang.py` no page error, and the release's platform walk: 0 page errors, 0 CSP blocks, no secret in storage.
- **Not checked:** real payroll figures and region names (long names or larger numbers may need fitting); any recording; the story on a real phone or tablet. Seen and not part of this change: in the English leadership story the summary scene shows two Arabic labels of the real-estate tax platform.
- **IDs:** FR-STORY-13, FR-STORY-20, FR-STORY-09.

## CR-2026-398 · The users page no longer offers switches for withdrawn items (202612142100)
- **Date:** 2026-12-14 · **Class:** Minor (users page lists only; no keys, no vault schema) · Open item from CR-2026-391, carried after the owner's «كمل».
- **Changed:** `web/tl_perm.js` and `build/remote_admin.js` drop «منصتي», «اسأل البيانات» / «اسأل عن بياناتك» (Transactions, Facilitation, Real-estate tax, Payroll, Monitoring) and «موجز القيادة» (Transactions, Facilitation), all withdrawn for everyone in CR-2026-390 and CR-2026-391. Switches already saved for them stay in the users' records and do nothing. FR-ADM-24; FR-RETA-03 and FR-PAY-03 button counts updated (5 and 1).
- **Checks:** the users page's permission list in a test build: 315 items, none of the withdrawn ones (323 with 8 of them before); `tools/ci_test.sh` 0 page errors.
- **IDs:** FR-ADM-24, FR-RETA-03, FR-PAY-03.

## CR-2026-397 · Tablets: the mailbox is cleared after each answer, and the control panel alerts on a quiet tablet or refused answers (server only)
- **Date:** 2026-12-14 · **Number:** CR-2026-396 was taken at the same time by the story-form change, so this is 397; source commit a05bab6 still says 396 in its message · **Class:** Major (PC server and control panel; no keys, no encryption change, no app or tablet change) · **From the tablet map proposals 5 and 7**, carried by the handoff board tickets «تنضيف صندوق التابلت بعد الرد» and «تنبيهات في لوحة التحكم» after the owner's «كمل».
- **Clearing:** `server/tablet-mail.js` gains a subject search and a remove (UID MOVE to the server's Trash, else flag deleted and expunge). `server/tablet-pack.js` removes, after a genuine answer, this tablet's own package and answer messages numbered up to the answered one; at most 400 looked at per round; a failure is logged and retried next round. Setting `tabletMailClean` (on by default).
- **Alerts:** `server/tablet-pack.js` counts answers that do not open with the pairing key (`refused`, `refusedAt` in the status, no content kept). `server/control.html` shows on the tablet card: no answer to the last send for `tabletQuietHours` (24) hours; refused answers in the last week, with what to do; the count of alerts beside «منوّر». `server/control.js` passes `tabletQuietHours`.
- **Not in this change:** the tablet itself does not yet report the forged packages it drops (needs a new APK); the threat model RISK-40 is updated.
- **Checks:** `design/tablet-app/tests/t_clean.py` 16/16 on the test mail service (package and answer gone after the answer, an ordinary message and another tablet's subject untouched, a forged later-numbered answer counted and kept, switch off, no password in the log); `t_alerts.py` 6/6 in a browser; `t_tablet.py` 43/43 (one check now finds the newest package by subject), `t_multi.py` passes. **Not checked:** against Gmail itself (the move to its Trash), on the owner's PC.
- **IDs:** RISK-40; runbook.
## CR-2026-396 · One story form everywhere, shot order in the Studio, big view on phone and tablet, the player bar rebuilt (202612142026)
- **Date:** 2026-12-14 · **Class:** Major (the story player and the Studio; no keys, no encryption, no top-level vault key, no outside service) · **Owner's request:** the Studio's «عرض كبير» does nothing on tablet and phone; the form «الحالي · مشهد ورا مشهد» «هنشيله خالص ومش هيبقة موجود ولا هيستجل تاني»; the form «السينمائي (تجريبي)» «هيبقة هو الشكل الوحيد وهيبقة هو نفسه الحكاية اللي بتشتغل في كل منصة وهنسمية الحكاية»; scene ordering in the Studio; the row of buttons in the story «محتاجة اعادة تصميم». Agreed before building: wide videos only until a tall cut exists, and ordering moves whole shots. Go-ahead «انشر» after screenshots of the test copy.
- **One form (`web/tl_story.js`, `web/tl_studio.js`, FR-STORY-13):** `build()` takes the shot cut whenever a story has one, without `TL_STORY_FORM`; this is what plays from each platform's «الحكاية», in the Studio's preview and in its videos. The Studio's «الشكل» choice, its note and the words «السينمائي» / «تجريبي» are gone. The scenes that were only in the earlier form are not built any more (Transactions: week, m_rise, m_dots, montage; Facilitation: acts_ch, montage), so they are not offered to the voice recorder. The Studio's purposes are the two wide ones; a saved tall choice becomes wide. «Deutsch» goes with the Transactions and Facilitation stories (FR-STORY-17 reworded).
- **Told to the owner before publishing, and accepted:** the leadership story as a shot cut has the Transactions and Facilitation chapters only (its real-estate tax and payroll chapters have no shots yet, 29 scenes); the real-estate tax and payroll stories have no shot cut and play as before.
- **Shot order (`web/tl_cx.js`, `web/tl_studio.js`, `build/remote_admin.js`, FR-STORY-18):** the Studio's scene list follows the shots; a shot moves with ▲▼, the opening and closing stay. The order is kept on the device (`tl_studio_sel.order`) and goes with that device's preview and videos; an admin can publish it as `story.shots.<story>` (second press asked for; the vault's `story` object, no new top-level key; `docs/data/data-model.md`). The player uses the Studio's order, else the published one, else the designed one. The admin screen's scene order stays for stories without shots and its save keeps `story.shots`.
- **Big view (`web/tl_studio.js`, FR-STORY-19):** where full screen is missing, refused or never answered within 0.7 s, the preview card fills the page above the top bar; the same button or Escape closes it.
- **Player bar (`web/tl_story.js`, FR-STORY-19):** one navy panel: time line with elapsed and total time (a press goes to that scene), scene number, close, previous, pause/continue, next, sound, repeat, full screen (only where the device has it), video (only where a tab can be recorded); drawn icons, 44px targets, spoken names, shown on movement, touch or focus for 3.5 s. A phone held upright gets a line asking to turn it.
- **Checks (local synthetic build, Chromium):** `design/story-one/tests/story_one.py` at 1440x900, 390x844 and 1180x820: no failed check (Studio names no form and no tall size; 15 shot groups with the 23 scenes; a move kept on the device and not applied to the platform's story; publish asks twice and writes only `story.shots`; big view with full screen switched off; the bar's names, sizes, time, pause, seek, mute, hiding, close). `order_walk.py` for Transactions and Facilitation: the three stories build as shots only, real-estate tax and payroll unchanged, a reversed and a published order are played, every join draws with no frame marked bad and no page error. `design/cinematic-form/tests/cx_de.py` (updated for the single form): 31 of 31. `design/film-withdrawn/tests/no_film.py`: no failed check. The release's platform walk `tools/ci_test.sh`: 0 page errors, 0 CSP blocks, no secret in storage.
- **Not checked:** a real phone or the tablet app (sizes were emulated in desktop Chromium); a real publish of the order (a stand-in replaced the vault publish); real data; the count the voice recorder shows on the owner's device; the tablet app's own full-screen behaviour.
- **IDs:** FR-STORY-13, FR-STORY-17, FR-STORY-18, FR-STORY-19, FR-STORY-07, FR-STORY-12.

## CR-2026-395 · Payroll opened: its key is given to the users the admin chooses, like any platform (202612141710)
- **Date:** 2026-12-14 · **Class:** Architectural (key distribution; reverses CR-2026-313) · **Owner's request and approval:** «وعاوز افتح كمان منظومة المرتبات», then «انشر» in answer to the approval question. ADR-0033.
- **Changed:** `build/remote_admin.js` and `build/build_single.js` write the payroll key into the bundle of each user given payroll; `build/unlock.js` no longer removes it for non-super users (FR-AUTH-10, RISK-03).
- **For the owner:** existing bundles hold no payroll key. Give payroll to the users you choose on the users page and press «نشر التغييرات»; they see it at their next sign-in.
- **Checks:** `design/cinematic-form/tests/pay_open.py` (3 cases, ordinary user), `tools/ci_test.sh` 0 page errors. **Not checked:** payroll with the real data; an independent tester.
- **IDs:** FR-AUTH-10, RISK-03, ADR-0033.

## CR-2026-394 · Real-estate tax opened again; direct links and empty data no longer stop it (202612141420)
- **Date:** 2026-12-14 · **Class:** Minor (no keys, encryption, vault schema or new service; who sees the platform is the key already in each bundle) · **Owner's request:** «عاوز افتح منصة الضرائب العقارية», then: he chooses the users himself on the users page, fix the direct link first, open with the data already published (9 Dec).
- **Opened (FR-RETA-04, FR-RETA-03):** `build/unlock.js` no longer removes the Real-estate tax key after sign-in (`var OFF=[]`). Users whose bundle carries the key see the platform at once; the owner sets them on the users page and publishes users.
- **Direct link:** before, `#p=reta` landed on the home page and dropped the link because the platform had no card. With the platform open, the link opens it on the asked view (desktop and phone).
- **Empty data:** with no snapshots the platform stopped half-built (`R.slice is not a function`). `web/shell.js` now shows a short message and starts the platform when data arrives.
- **Checks:** `design/cinematic-form/tests/reta_link.py` (direct links, 4 cases), `tools/ci_test.sh` 0 page errors, `cx_de.py` 32/32. **Not checked:** the platform with the real data; an independent tester (the owner released before the tester role ran).
- **Not in this change:** payroll (CR-2026-395) waits for the owner's decision on putting its key back into chosen bundles (reverses CR-2026-313).
- **IDs:** FR-RETA-04, FR-RETA-03.

## CR-2026-393 · The control panel redesigned: live path, count-downs, tablets as cards, live record (no app change)
- **Date:** 2026-12-14 · **Class:** Major (the panel's page and what its program reports; no keys, no encryption, no new action, no new address, no outside service, vault untouched) · **Owner's request:** «TAX Lens · لوحة تحكم السيرفر عاوزك تعيد تصميمها بهوية ايتاكس وعاوزها تبقة اكثر تفاعلية وعاوز التابلت اللي بربطها تكون ظاهرة ككروت كدة واللي متصل منها منور واي حاجة بتحصل يكون باين التوقيت بتاعها وفاضلها قد ايه»; go-ahead «انشر» after the preview (video and screenshots of a test copy).
- **The page (`server/control.html`):** the platform's own tokens (navy, white, the red rule; Cairo only when it is installed on the PC, otherwise the system font, because the page asks no outside address). A navy band shows the path: published version, server, internet address, tablets; a line carries dots only while something really moves on it (a sync job, a send to a tablet, an open address) and one signal crosses it when an automatic sync, a tablet round or a sign-in from the internet arrives. Three count-downs: next automatic sync, next tablet round, next daily copy. «شغال دلوقتي»: each order with its start time, elapsed time and what is left, then its result for twelve seconds. The tablets are device-shaped cards: lit when the tablet answered the last package, amber with a running clock while an answer is awaited, red when it refused a package, unlit before its first answer; each with the time of the last package and the last answer. «السجل الحي»: every event with its time to the second, new ones marked as they arrive, five filters, and a press on a tablet event shows that tablet's card. Orders that sign users out or unpair a tablet ask first in a dialog. The same entry, the same fixed list of actions.
- **What the panel's program now reports (`server/control.js`, read-only additions to `/api/state`):** per job when it started, how long it took and how long the last good run took (the estimate); when the server started and how often it does its rounds; each tablet's last round (the time its state file was written); the latest daily copy; the server's start and its tablet rounds as events of the record; and the panel's own orders (kept in memory, the file record is unchanged). No new route, no new action.
- **The server (`server/taxlens-server.js`):** on start it writes `logs/server-started.json` (start time, minutes between syncs and between tablet rounds) and a `START` line in its log. Nothing else changes; the app never reads the file.
- **Stated on the page, not hidden:** a tablet talks through its mailbox, so «منوّر» means it answered the last package, not that it is switched on now; an estimate is the last good run of the same job since the panel started, and without one the page says so; with a server that was started before this change the count-downs show nothing instead of a guess.
- **Checks (`server/test_control.py`, Linux, a test server and made-up tablets on a closed local port, Chromium):** all checks passed: entry by ticket and the locked page; the new fields before and after start; start file and `START` line; job timing and the estimate on a second run; restart moves the start time; tablet rounds and the panel's orders in the record; an unknown action and a change without the panel's header still refused; the page's policy unchanged and no inline style in it; in the browser the hub, the three count-downs moving, the three card states and which screen is lit, the waiting clock, a backup shown running then done, filters, event to card, the confirm dialog (Escape, back, yes), restart and stop from the page, pairing form, no console error, no outside request, no sideways scroll at 1440, 800 and 390, and no travelling dots with reduced motion. Run against the files before the change the test stops at the first new field. The read-only (tablet) copy of the server still starts and writes its start file.
- **Not checked:** Windows itself on the owner's PC (his browser and fonts, the real Funnel state, the desktop icon replacing the running panel); a real tablet answering; a real automatic sync or tablet round arriving while the page is open (those events were written into the test log by hand); `test_tablet.py` was not run (it needs a synced site).
- **On the owner's PC:** the four files were put in `Documents\TaxLens\server`. The page is new at once; the panel's program is replaced on the next press of the desktop icon; the count-downs and the running time appear after the next restart of the server (a restart signs users out).
- **IDs:** ADR-0028, RISK-38 (unchanged), ADR-0030, ADR-0031.

## CR-2026-392 · German for the cinematic form of the Transactions and Facilitation stories (202612140400)
- **Date:** 2026-12-14 · **Class:** Major (a fourth story language; no keys, no encryption, no vault schema, no new external service) · **Owner's request:** «عاوز ازود اللغه الالمانية لحكايات التسهيلات والتصرفات … واللغة الالمانية هتترجم من اللغه الانجليزية», then «هنخلي تسجيل الالماني للشكل السينمائي فقط».
- **Where German exists (FR-STORY-17):** in «استديو الحكايات», when the form is «السينمائي» and the story is Transactions or Facilitation. The language list shows «Deutsch» only then (`deOK()` in `web/tl_studio.js`); another form, story or size takes the choice back to English. The story player on the platforms is not changed: it still offers Arabic, English and French, German is not written to its remembered language, and German asked for outside the cinematic form plays in English (`web/tl_story.js`).
- **The translation (`web/tl_story_i18n.js`, `web/tl_cx.js`, `web/tl_story_fx2.js`):** written from the English text: 198 scene strings of the two stories (52 of them narration), the 199 phrases the shots write, 27 governorates and Egypt, 49 countries, 7 sectors and the 419 ISIC Rev.4 activity titles. `L3()` takes the German as a fourth argument and falls back to English when there is none. Figures and dates the German way (4.712 · 1,84 Mrd. · 92 % · 14. Dezember 2026); the rewrite of figures on the story screen is safe to run twice. Four governorates take an article after «in», «von», «nach» (am Roten Meer, im Neuen Tal, im Nord-Sinai, im Süd-Sinai). «Activity» is «Branche», «sector» is «Sektor», «tax office» is «Finanzamt», «governorate» is «Gouvernement». Not reviewed by a native speaker.
- **Recording (`build/remote_admin.js`, `web/tl_story.js`):** the voice job list gains German for the two stories; `TL_STORY_TEXTS` in German returns only the scenes the cinematic form plays (`TL_STORY_CX_HAS`), so `week`, `m_rise`, `m_dots` and the like are not recorded. Packs: `story/tsrf-de.json`, `story/simp-de.json`, encrypted per scene with the platform key as before (ADR-0014). Until they are recorded the German film shows its text in the lower bar.
- **Also corrected, all languages:** the Facilitation map wrote «27 governorate» / «27 gouvernorat» in English and French; it now takes the plural like the other counts.
- **Checks (`design/cinematic-form/tests/cx_de.py`, synthetic build, Chromium):** 32 checks passed (narration, both films scene by scene, studio rules, file names, fallback). Arabic, English and French narration of the three stories and the English and French film text of both stories compared with the build before the change: identical apart from the plural above. Contact sheets of all 46 German scenes were looked at; six labels that did not fit were shortened. `tools/ci_test.sh`: 0 page errors, 0 CSP blocks.
- **Not checked:** the German with real data (activity names and long governorate lists may be longer than the test data); the German voice (recorded after the release, from the admin account); a native speaker's reading.
- **IDs:** FR-STORY-17, FR-STORY-05, FR-STORY-07, FR-STORY-13.

## CR-2026-391 · «اسأل عن بياناتك» and «موجز القيادة» withdrawn for everyone; users are published once, on the owner's press (202612140320)
- **Date:** 2026-12-14 · **Class:** Major (when user changes are published; two features withdrawn; no keys, no encryption, no vault schema change) · **Owner's request:** «عاوز اقفل اسال عن بياناتك في كل المنصات والشاشة الرئيسة وموجز القيادة كمان لكل المنصات ولكل المستخدمين»; «لما اعمل تعديل علي المستخدمين عاوز اعدل كل المستخدمين وبعدين في الاخر ادوس نشر».
- **Publishing users (`build/remote_admin.js`, FR-ADM-23):** the screen published by itself half a second after each applied change, so each user went out as a publish of its own (three «Update users» commits for three edits). The timer is removed: changes wait in the draft, the bar counts them, «نشر التغييرات» publishes them together. The form button reads «تطبيق». The browser asks before the page is left with changes waiting (not when the platform locks itself: `TL_LOCK` marks it, `build/unlock.js`). The publish itself (fetch, merge, sign, verify) is unchanged. **Changed with it:** password requests queued by users are taken into the draft when the screen opens, as before, but are no longer published by themselves: they wait for the owner's press like any change.
- **«اسأل عن بياناتك» (`web/tl_ask.js`, `tl_v2.js`, `tl_lux.js`, `tl_im_side.js`, `tl_im_dock.js`, FR-UX-70):** withdrawn for every user from every way in. The code stays behind `ASK_OFF`. The per-user switches `*_ask` have no effect while this stands. The interactive map's own question box stays.
- **«موجز القيادة» (`web/tl_tsrfbrief.js`, `web/simp_app.js`, FR-UX-71):** the card is not drawn in Transactions or Facilitation for any user; the code and the facts stay. The per-user switches for it have no effect while this stands.
- **Checks (`design/ui-391/tests/t_391.py`, the new build against the build before it, Chromium):** 13 checks. «اسأل البيانات»: before, offered on the home screen and in the four systems in both designs and on a phone; after, no visible control names it anywhere, no page errors. Users: two users edited and applied, no request to the publishing service (the older build tried to publish by itself after the first), the bar reads 1 then 2 and shows «نشر التغييرات», a reload asks first. The release workflow's platform walk (`tools/ci_test.sh`) passes.
- **Not checked:** the brief card with real data (the test data draws no brief in either build, so its absence there proves nothing; the change is that the card is never built); a real publish of several users at once from the owner's account (the first one is the owner's next edit); the leave question in the tablet app (a WebView may not show it).
- **IDs:** FR-ADM-23, FR-UX-70, FR-UX-71, FR-ADM-02, FR-ADM-07.

## CR-2026-390 · Zoom in the top bar; «منصتي» and «وضع الاجتماع» withdrawn; menu closes on a second press; no pull-to-refresh; what stays after sign-out (202612140230)
- **Date:** 2026-12-14 · **Class:** Major (sign-in behaviour after sign-out changes, ADR-0032; no keys, no encryption, no data, no vault change) · **Owner's request:** five points on the top bar and the sign-in screen, plan shown first; answers: the meeting-mode icon, for all users, «تذكرني» fails on the tablet and the PC after «تسجيل الخروج»; on what stays after sign-out: «الاسم + البصمة».
- **Zoom (`web/tl_v2.js`, FR-UX-67):** «A−» and «A+» in the top bar, steps 90/100/110/125/150%, kept on the device (`tl_zoom`). It is the page's own zoom, which layout rules reading the screen width do not see, so a step is offered only while the screen width divided by it leaves 820px, and the bar is measured after each change and whenever its controls change: the zoom steps down if a control left the screen. A narrower screen shows the largest step that fits; the chosen step returns on a wide screen.
- **Withdrawn (`web/tl_design.js`):** «منصتي» and «وضع الاجتماع» are off the bar for every user, on the home screen and in every system, and so off the phone sheet that mirrors them. The code stays. The permissions switch «منصتي» (FR-ADM-16) has no effect while this stands.
- **Menus (`web/tl_v2.js`, FR-UX-68):** a second press on the account button, or the systems button, closes its menu (it closed and opened again at once).
- **Pull-to-refresh removed (`web/tl_global.js`, FR-UX-69):** dragging down at the top of the page reloaded the platform, which signed the user out wherever nothing was remembered. Removed; the browser's own gesture is switched off (`overscroll-behavior-y`).
- **After sign-out (`build/unlock.js`, FR-AUTH-22, ADR-0032):** the name stays; with fingerprint sign-in on, its record stays marked signed-out and only the device check opens it; a password remembered without a fingerprint is deleted, as before. An account changed by the admin keeps the name. FR-AUTH-05 reworded; RISK-32 notes that its residual now holds after sign-out.
- **Checks (test build, dummy user, Chromium, touch):** `design/ui-390/tests/t_ui.py`, 30 checks: the two buttons gone on the home screen and inside a system; zoom steps, limits, reload; both menus open, close, swap; a 400px finger pull at the top does not reload; sign-out with «تذكرني» leaves the name only and asks for the password, also after a reload; signing in again remembers; unticking forgets; with the fingerprint on (app channel) the record stays signed-out, no prompt by itself, the button signs in; with no device check the password is asked and the record is reduced to the name. `t_zcap.py`, 10 checks: 1280 wide up to 150% with the bar intact inside a system; 800 wide shown at 100% with the choice kept and returning; 1024 wide steps down to what the bar holds. Every inline script passes `node --check`.
- **Not checked:** the zoom on the real tablet and with real data (chart tooltips and map clicks under zoom; no chart or map had data in the test build); the phone layouts; the fingerprint flow on a real device.
- **Left as is:** the admin matrix still lists the «منصتي» switch.
- **IDs:** FR-UX-67, FR-UX-68, FR-UX-69, FR-AUTH-22, FR-AUTH-05, FR-ADM-16, ADR-0032, ADR-0022, RISK-32.

## CR-2026-389 · Several tablets, each on its own mailbox; fingerprint and downloads inside the tablet app (202612132330)
- **Date:** 2026-12-13 · **Class:** Architectural (a new channel between the app's page and the device; one key and one mailbox per tablet; ADR-0031, RISK-41) · **Owner's go-ahead:** «انا هيكون عندي اكتر من تابلت وكل تابلت ليه ايميل منفصل … الدخول بالبصمة يشتغل … تنزيل الحكاية زي ما هي شغاله دلوقتي», then «ابدا»; on permissions: «لما احدد الصلاحيات لمستخدم بعينه تكون متاحة علي التابلت لما ادخل بالمستخدم».
- **Several tablets (`server/` in taxlens-src, the owner's PC):** `tablet-pack.js` keeps each tablet in `private\tablet\<id>\` and `tablet-out\<id8>\`; a pairing takes a name, the tablet's own mailbox and app password; one round sends to every tablet; `send`/`unpair` take `--tablet`; mail servers of another provider by domain (`tabletMailByDomain`). `taxlens-server.js` logs each tablet's result. Control panel: «التابلتات» lists a card per tablet (name, mailbox, last answer, its own send, cable package and «افصل»; the confirmation sits under that card) and «أضف تابلت». The tablet side is unchanged.
- **Permissions on a tablet:** no new mechanism; users and permissions are the signed vault, which reaches each tablet in its next package and applies at its next sign-in check (ADR-0031).
- **App (`build/unlock.js`):** in the tablet app only (user-agent marker and `127.0.0.1:8790`), the page takes a message channel from the app (no sending window) and uses it for «الدخول بالبصمة» (Android's own prompt instead of WebAuthn, FR-AUTH-21) and for saving `download` links on `blob:`/`data:` addresses into Downloads/TaxLens with the platform's name (FR-STORY-16). In a browser nothing changes.
- **Android app (`server/android-app/`):** `Bridge.java` (channel to the main frame of the app's own origin only; `BiometricPrompt`; saving through MediaStore, 2 GB cap, names cleaned); `MainActivity` hands the channel after each load, adds the marker, saves plain links of the copy with the page's cookie; `USE_BIOMETRIC`/`USE_FINGERPRINT` permissions; Arabic steps updated. A new APK is built from the published copy after this release.
- **Checks:** `design/tablet-app/tests/`: two tablets on two test mailboxes, 17 checks (separate keys and codes, one round to both, one offline, one unpaired alone, ids checked, a newer vault reaches the tablet); one-tablet packages and mail again, 43 checks; the app's Node part: PC → mail → app → answer and the control port; the panel's tablet list in a browser, 13 checks; the panel's 39 checks; `t_bio.py` in Chromium playing the app, 14 checks (a frame from another site cannot pose as the app, fingerprint on and sign-in by itself, refused then accepted, a 2.5 MB video saved whole with its name, a link clicked by hand, a browser unchanged); every inline script of the build passes `node --check`; the Java compiles against Android 34; file-name cleaning on path characters.
- **Not checked:** the app on a real tablet or emulator (none here): the system fingerprint prompt, the channel in a real WebView, saving into Downloads; a real second Gmail mailbox.
- **IDs:** ADR-0031, RISK-41, FR-AUTH-21, FR-STORY-16, FR-AUTH-16, RISK-32, RISK-40, ADR-0030.

## CR-2026-388 · The tablet as an Android app, updated from the PC through a dedicated mailbox (no app change)
- **Date:** 2026-12-13 · **Class:** Architectural (new place the platform runs, new external service, new keys; ADR-0030, RISK-40) · **Owner's go-ahead:** the fully automatic mailbox (over the recommended one-tap download), an APK with the data inside, and the Android SDK licence for the build.
- **What (`server/` in taxlens-src):** `android-app/` (Java, native bridge, manifest, `build.sh`, `make-assets.js`, Arabic steps): an Android app that runs nodejs-mobile 18.20.4 with `tablet-app.js`, which starts the read-only `taxlens-server.js` on `127.0.0.1:8790` and the tablet side of `tablet-pack.js`; carries the published copy and unpacks it on the first run. `tablet-pack.js` + `tablet-mail.js`: sealed update packages (AES-256-GCM, pairing key, one-time code), SMTP/IMAP over TLS, split above 15 MB, answers from the tablet, cable files. `taxlens-server.js`: on the PC a round every 5 minutes once paired. `control.js` / `control.html`: section «التابلت» (pair, one-time code, status and the tablet's answer, send now, send the platform, file for the cable, unpair); the desktop icon replaces an older running panel. `sync-from-github.js` exports its file list.
- **APK:** `TaxLens.apk` 226 MB (published copy 202612132235, vault 23, 300 files), arm64-v8a and armeabi-v7a, minimum Android 7, signed with a new key kept on the owner's PC.
- **Checks:** packages and mail against an independent test mail service (aiosmtpd + pymap behind TLS), 43 checks: pairing (wrong password, wrong code), first round, data update, platform files only when asked and only the changed one, missing file asked for, junk mail, a package locked with another key, a replayed package, a vault with a bad signature and an older one, 7 paths outside the copy, a 36 MB update in 3 messages, cable, no connection, unpairing, no password or key in any record. The app's Node part run on a copy unpacked from the APK with Java's zip reader (all 300 files identical to the published copy): platform up with the sign-in gate, publishing refused, the control port refuses no token, a wrong token, a web page and another host; a full round PC → mailbox → app → answer with a data file and a story voice file; the sign-in screen in Chromium with every outside address refused. Control panel: its 39 checks, and the new section in a browser (wrong password, code shown once, send, cable file, unpair, nothing secret in the logs). APK: manifest, permissions, signature, native libraries and 16 KB alignment inspected.
- **Not checked:** the app on a real Android device or emulator (no emulator here): installing, unpacking, the WebView, the background job, the picker; Node.js 18 itself (run with Node 22; no feature newer than 18 is used); Gmail itself (sign-in with an app password, attachment handling, the "All Mail" folder).
- **IDs:** ADR-0030, RISK-40, ADR-0029, ADR-0028, ADR-0027, ADR-0023.

## CR-2026-387 · The presentation film is withdrawn (202612132235)
- **Date:** 2026-12-13 · **Class:** Minor (a story removed from the studio; no keys, no data) · **Owner's decision:** «انا عاوز الغي فيلم العروض من استديو الحكايه ومش هيكون موجود تاني بعد كدة», then «انشر».
- **What (`web/tl_story.js`, `web/tl_studio.js`):** «فيلم العروض» (CR-2026-177) is no longer a story: its name, scene list and default switch are removed and it builds no scenes, so the studio does not offer it and the admin's voice recording skips it by itself. A browser that last had it selected opens the first story. `web/tl_film.js` stays: the leadership story uses its cinematic drawing.
- **Data repository:** the published voice files `story/film.json`, `story/film-en.json`, `story/film-fr.json` are deleted (they remain in the repository's history).
- **Checks:** `design/film-withdrawn/tests/no_film.py` on the local harness: `fails []`.
- **Not checked:** the copies of the three voice files on the internal server (they are not read by anything once the story is gone).
- **Also on 13 December (no code change):** after the owner's upload of the new source files (30,657 registrants read), the story voices were recorded from the admin screen: 181 scenes, 23,300 characters; voice files published for the Transactions, Facilitation and leadership stories in Arabic, English and French (and for the film, before its withdrawal). The studio reports the Transactions voice as ready.
- **IDs:** FR-STORY-08.

## CR-2026-386 · Transactions: the SAP exports as the weekly source; analyses without data are not drawn (202612132154)
- **Date:** 2026-12-13 · **Class:** Major (how a data source is read; analyses removed from screens; no keys, no top-level vault change) · **Owner's decision:** after the structure report of the two new files, «1. عدّل مركز التحديث يقرا الملفين الجداد. 2. التحليلات اللي بياناتها ناقصة هنشيلها», then «انشر».
- **Background:** from 13 December 2026 the weekly source is two SAP exports (`ZREG_ADD`, `ZINNCOME`) with English titles and a technical suffix. They carry no tax due, transaction value, passport or national ID (and no names). The raw files did not leave the admin PC: their shape was read with a local tool (`tools/xlsx-structure`: titles, counts, masked patterns, no values).
- **Reading (`web/tl_tsrfgeo.js`, `web/tl_update_center.js`):** both forms are recognised; titles are normalised; the registrants sheet is recognised first (the new one also has office code and governorate); a registrant without an office is counted (the new export leaves the office empty where the old one wrote `#`); the newest file of each kind is taken by the date in its name. The merged map data carries `cap {amt, val, frtx, uid}` and leaves a part out instead of writing zero. Earlier-format files give the same merged result as before.
- **Not drawn when the part is missing (data-driven; returns by itself if the source carries the column again):** map and offices: tax metric, tax tile, «أكبر 10 مأموريات في الضريبة المستحقة», tax rows and columns, tax lines of the quick reading, tax measure of the concentration card. Foreigners: transaction tiles, «أماكن الوحدات اللي باعها أجانب», «أسباب التحويل للفحص», «أكتر المأموريات تعاملاً مع الأجانب», «شرايح القيمة والتكرار», transaction rows of the comparison (registrant-based parts stay). Channels: «المتصرفين اللي عملوا تصرف فعلاً», «التحويل حسب أسبوع التسجيل». Interactive maps: tax metric, foreigners mode, tax rows of the office card. Expansion scenario (simulation and leadership map): the tax estimate. Until the owner uploads the new files the published data of 6 December still shows everything.
- **Unchanged:** collections figures of the summary, weekly and monthly pages (they come from the daily file); every count-based analysis.
- **Checks (synthetic files only):** `parse_new.py` (old format identical, new format fully counted, caps false), `pick_files.js` (file picking on names), `screens_new.py` (seven tabs: no figure from a missing part, no NaN, no page error; old-format data still shows tax), story texts smoke run, `perm_user.py`, `tidy1.py`: no failures.
- **Not checked:** the real files (first real read is the owner's upload, which shows old against new before publishing); the whole upload through the update centre screen and the registrants-only merge end to end; the expansion scenario's explanatory paragraph in English falls back to Arabic when the tax wording is left out; the admin permissions list still lists switches for cards no longer drawn.
- **IDs:** FR-DATA-12, FR-TSRF-15, FR-TSRF-10.

## CR-2026-385 · Home on desktop re-set on one column system (202612132100)
- **Date:** 2026-12-13 · **Class:** Minor (layout of the home screen on desktop; no keys, data or permissions) · **Owner's report:** a screenshot of the live home on a wide screen, «شكل الصفحة دي تحسه مش متناسق وفيه مساحات فاضية كتير ومحتاج اعادة تصميم»; then «انشر» after before/after screenshots of the test build.
- **What was uneven:** the stage and the row under it used two different column systems, so no edge lined up; the scale's red line ran the full width of the page and through the cards; the focus block sat in a column far wider than its figure; the cards were small inside a wide column; the tools were underlined text links beside a boxed news panel.
- **What (`web/tl_im_shell.css`, `web/tl_im_home.js`; 901px and wider):** one pair of column lines for the whole screen. The focus block has a fixed width (480 to 700px) shared by its brackets, scale and figures (equal parts with thin dividers); the red line stays inside the block. The cards take the rest and grow to 400px (the second pair of side cards needs a 900px row). The weekly news sits exactly under the focus block; the tools sit under the cards, centred on their axis, as white buttons of one height in the same family as the news panel. On short or narrow desktop windows the news is one wrapped line and the tool buttons are smaller, so the page keeps its height. `fit()` sets a figure smaller when it is wider than its brackets.
- **Unchanged:** every block, word, figure and button (nothing added, removed or calculated); phone and tablet-portrait layouts; the turning cards' behaviour.
- **Checks (local harness, synthetic data):** `design/home-layout/tests/home_layout.py` at 1920x967, 1440x900, 1366x768, 1280x720, 1024x768 (Arabic) and 1440x900 (English), admin and a stand-in user: `fails []`; `carousel.py`, `perm_user.py` (three sizes), `tidy1.py` (two accounts): `fails []`. Page height against the previous layout on the same build: 1024x768 unchanged (fits), 1280x720 now fits (was 20px over), 1366x650 21px shorter (still scrolls).
- **Not checked:** a real wide monitor; an account that has the «محتاج انتباهك» panel beside the news; a real phone or tablet.
- **IDs:** FR-UX-66, FR-UX-65, FR-UX-29.

## CR-2026-384 · Tablet copy: simpler install (no app change)
- **Date:** 2026-12-13 · **Class:** Minor (install scripts and guide, `server/android/`) · **IDs:** ADR-0029 · **Request:** «انا عاوز طريقة اسهل من كدة»; the owner chose «Termux بس بخطوات أقل» over a download button in the platform.
- **What:** one app instead of two (Termux:Boot is optional; the copy starts whenever Termux opens); a direct link to the Termux build F-Droid suggests (0.118.3, `com.termux_1002.apk`); one line that asks for the storage permission, waits for it and takes the newest `TaxLens-Tablet*.tar.gz` in Downloads (a second download named «(1)» works); Node.js installs with no questions (`--force-confnew`); the battery exemption is asked through `termux-wake-lock`.
- **Checks:** the one line run end to end in a stand-in home folder with the package saved as `TaxLens-Tablet (1).tar.gz`: extracted, synced, started, portal 200, stopped. Not run on a real tablet.

## CR-2026-383 · Home cards: the platform's name and its two buttons only (202612132017)
- **Date:** 2026-12-13 · **Class:** Minor (shape of the home cards; no keys, data or permissions) · **Owner's request:** «خلي الكارت فيه اسم المنصة وزرار الدخول والحكاية فقط واظبط شكلها والتصميم بتاعها», then «انشر» after two screenshots of the test build.
- **What (`web/tl_im_home.js`, `web/tl_im_shell.css`):** a card of the turning row (CR-2026-380) now holds the platform's name and its buttons only. The name sits in the middle over a short red rule; the buttons are two equal pills 44px tall, enter filled and story outlined (a card with one button gets one full-width pill); the middle card carries one quiet circle. The card is shorter and a little narrower.
- **Withdrawn from the home screen:** on each card the main figure, the weekly bars (CR-2026-228), the change line against last week and the order number. The figures of the platform in focus stay in the focus block beside the row; the weekly bars and the change line are no longer shown on the home screen (they remain inside each platform). The bar helpers were removed from the source.
- **Unchanged:** the turning row and its controls, which buttons a user gets (the story still follows the permissions matrix), where the buttons lead, the focus block.
- **Checks (local harness, synthetic data):** `design/home-carousel/tests/carousel.py` with three new checks (a card holds the name and buttons only; buttons 44px tall and inside the card; the two buttons equal) at 1440x900, 800x1280, 390x844, Arabic and English, and reduced motion: `fails []` for the admin (4 platforms) and a stand-in user (3 cards); `perm_user.py` at three sizes and `tidy1.py` on two accounts: `fails []`.
- **Not checked:** a real phone or tablet; more than four platforms on a real screen.
- **IDs:** FR-UX-65, FR-UX-29.

## CR-2026-382 · A read-only copy of the platform on the owner's Android tablet, opened with no connection (ADR-0029, no app change)
- **Date:** 2026-12-13 · **Class:** Architectural (new place the platform runs; reviewed with the owner, go-ahead «تمام») · **IDs:** ADR-0029, ADR-0027, ADR-0023, NFR-AVL-02, RISK-09, RISK-39
- **Request:** «عندي تابلت شغال اندرويد وعاوز اعمل نسخة محلية علي الجهاز بنفسه من غير ما احتاج اشتغل علي الانترنت» — the same as the internal server on his PC, on the tablet itself. Improving the browser's offline cache was offered first and declined.
- **What (`server/` in taxlens-src):** `taxlens-server.js` gets `readOnly` (no publishing, no backups, 403 to another host or a proxy header). `sync-from-github.js` gets `vaultKey`: the vault is fetched first and the whole repository's update is refused when its signature fails or it is older; a read-only copy without a key does not sync. `tl-server.js` maps the organisations' logos to the server's own portal copy. New `server/android/`: config (read-only, 30-minute sync, the vault's public key), install, start, stop, sync and boot scripts for Termux, Arabic steps, and `pack.sh` for the one-file package `TaxLens-Tablet.tar.gz`.
- **The vault's public key** was recovered from the published signatures: all 21 signed vaults in the repository's history (seq 1 to 21) verify with one key, the one in `config.android.json`. It is a public key, not a secret.
- **Found on the way:** the GitHub portal's offline cache does not open after a single online visit (the app switches design after sign-in and that copy comes on the next visit); recorded in ADR-0029, not changed.
- **Checks (Linux, Chromium):** `server/test_tablet.py` with every outside address refused, on a full 271 MB copy: the sign-in screen opens; the 20 libraries the app names are all on the device with SRI; publish and delete → 403; another host and a proxy header → 403; sync without a key refused, with a wrong key refused and nothing changed; by hand, a changed vault with the right key is taken and an older one is refused. The install was run end to end in a stand-in home folder (sync, start, portal 200, publish 403, start-on-open line, boot script, stop). Not run: on a real Android tablet and Termux, and signing in on the copy (no real password used).
- **Not changed:** the app (no `var MY` bump, no release); the PC server's behaviour when `readOnly` is off. `server/test_server.py` fails the same 10 checks before and after this change: it predates the sign-in gate (data now answer 401 before sign-in).

## CR-2026-381 · Internal server: the real cause of the sync stops, a file left open by a broken download (no app change)
- **Date:** 2026-12-13 · **Class:** Minor (fix, server programs only) · **Found from the owner's own logs** (read with his approval): the first sync after each release today stopped with EPERM (14:31 UTC on `app.html`, 15:39 on `app-v2.html`), the automatic one as well as the one by hand, and it only went through after the server was restarted. So the cause was not a passing lock, as CR-2026-378 assumed, and waiting 15 seconds would not have cured it.
- **Cause:** the server sent files with a read stream that was never closed when the connection broke in the middle. Each broken download of the app left the file open inside the server for good, and a stalled one held it for as long as the connection stayed. On Windows an open file cannot be replaced, so the new release could not be put in place. Reproduced on Linux: 3 broken downloads left 3 open handles.
- **Fix (`server/` in taxlens-src):** `taxlens-server.js` closes the file as soon as the connection goes away, and closes a connection with no traffic for two minutes (`idleSeconds`). `sync-from-github.js`, `activate.js` and the server's write path no longer depend on that: after 2 seconds (1 for the write path) they step the old copy aside under another name, which Windows allows for an open file, and put the new one in its place; the old copy is deleted as soon as nothing holds it (a sweep at each sync); a name is never left empty.
- **Checks (Linux):** after the fix 3 broken downloads leave 0 open handles, a stalled one is closed by the idle limit, full and range downloads still work; with a stand-in that behaves like Windows for a held file (cannot be replaced or deleted, can be renamed): sync, activate and the admin write all succeed, the stepped-aside copy is swept by the next sync; a file that can be neither replaced nor renamed: stops with the reason, the old file intact, nothing left behind; the control panel's 39 checks pass on the new code. Not checked: Windows itself (that renaming an open file is allowed there is Windows' documented behaviour for files opened with delete sharing, which Node uses; the next release on the owner's PC is the test).
- **Number:** first written as CR-2026-380; renumbered because another session's release took that number the same minute.
- **Seen working on the owner's PC from the same logs:** the control panel (CR-2026-379): entry by the desktop icon, sync now, manual backup (247 files), opening the folders. Not tried there yet: start, stop, restart, Funnel on / off, emergency lock.
- **On the owner's PC:** all three programs replaced in `Documents/TaxLens/server`. `taxlens-server.js` there is byte-identical to the source after CR-2026-380 and this change (the other session's `tl-install.js` lines included). The server's own fix takes effect at its next restart; the sync and activate fixes at once.
- **IDs:** ADR-0027, RISK-36.
## CR-2026-380 · Home: the platform cards as one turning row (202612131821)
- **Date:** 2026-12-13 · **Class:** Minor (shape and motion of the home screen; no keys, data or permissions) · **Owner's request:** the cards should keep the page's shape when platforms are added and move in a turning motion; he approved the card-carousel sketch (prototype canvas, representative figures), chose navy and white, then «انشر».
- **What (`web/tl_im_home.js`, `web/tl_im_shell.css`):** the column of platform sheets on the home screen is now one row that closes on itself. The card in the middle (navy, white text) is the platform in focus and the large figure follows it; the cards beside it are white, smaller and dimmed; the rest wait behind the middle one. Arrows, dots, a swipe, the arrow keys or choosing a side card turn the row. The middle card or its buttons open the platform as before; on entry a navy sheet grows from the card to the window (not under reduced motion, not for the story button).
- **Behaviour change:** a platform no longer comes into focus when the pointer passes over it; focus changes only on a deliberate action.
- **Unchanged:** every value is still read from the existing tiles (nothing calculated), each user sees only the platforms whose key he holds, the story button still follows the permissions matrix, the rest of the home screen.
- **Accessibility:** only the middle card is read and takes Tab; arrows and dots are 44px targets named with the platforms' names (`aria-current` on the active dot); arrow keys follow the reading direction.
- **Checks (local harness, synthetic data):** `design/home-carousel/tests/carousel.py` at 1440x900, 800x1280, 390x844, Arabic and English, and reduced motion: `fails []` for the admin (4 platforms) and a stand-in user (3 cards); `perm_user.py` at three sizes and `tidy1.py` on two accounts: `fails []`. The place rule was run for 1 to 9 cards in node.
- **Not checked:** a real phone or tablet; more than four platforms on a real screen.
- **Also in the source (internal server, ADR-0027; already on the owner's PC, no app change):** `server/tl-install.js`, an "install as an app" invitation on the server's sign-in screen (the owner's choice for keeping the long address out of the users' sight), served at `/tl-install.js` and added to the offline shell (`site-sw.js`, cache v2); `6-funnel.cmd` now resets and reopens Funnel on every run (needed after the machine was renamed to `taxlens`). Checked earlier on a local test server: the invitation shows on an iPhone browser, closes and stays closed, and does not show on a desktop browser; the Android install prompt was not tested.
- **IDs:** FR-UX-65, ADR-0027.

## CR-2026-379 · A control panel for the internal server, on the owner's PC only (no app change)
- **Date:** 2026-12-13 · **Class:** Architectural (a new program that gives orders to the machine; ADR-0028, RISK-38) · **Owner's go-ahead:** «واعمل صفحة الادمن دلوقتي», after the preview canvas.
- **What:** `server/control.js` + `server/control.html` (Node.js standard library, one page, no outside address), `8-control-install.cmd` (desktop icon, once), `9-control.cmd` (what the icon runs), `run-control.cmd` / `run-control.vbs`. The panel shows the server's state (up or down, sign-in gate, version here against the published one, Funnel, backups, today's activity without names) and runs a fixed list of actions: start, stop, restart, sign everyone out, sync now, activate the waiting release, backup now, Funnel on / off, emergency lock, start-with-Windows, automatic sync, open the folders.
- **Safety:** additive (the server's own start-up chain is untouched, the `.cmd` files keep working); 127.0.0.1 and its own port, never behind the internet address; entry by a one-time ticket from the desktop icon, no password; every change needs the cookie, the panel's own Origin and a custom header; never stops a process that is not the server; the app and its version are unchanged.
- **Checks (Linux, test server, stand-ins for GitHub and Tailscale):** 39 checks of entry and actions: no session → nothing; wrong, reused or old ticket refused and used up; another host, a proxy header, the platform's own origin, a missing header, an unknown action, a GET all refused; start, stop, restart (new process), a different program on the server's port left alone; sync updates files and version; an unsigned release refused; backup copies data without app files; Funnel on / off; emergency lock; the panel's own record holds every action and no ticket. In a real browser: locked page without the icon, entry removes the ticket from the address, the actions work from the page, another page in the same browser can neither command nor read the panel, no console error, no outside request, phone width without sideways scroll.
- **Not checked:** everything that is Windows itself: the desktop icon and `.cmd` files, finding and stopping the server's process (`netstat`, `tasklist`, `taskkill`), starting it through `run-hidden.vbs`, the Windows yes/no question for Funnel, the start-with-Windows switch, opening folders, and the comparison with the published version over the real network. The owner's first run is the test.
- **Not built (shown in the preview, left for a later stage):** going back to an earlier release, restoring a backup from the page, a second disk for backups, the keep-awake switch, a live count of signed-in users.
- **IDs:** ADR-0028, RISK-38, ADR-0027.

## CR-2026-378 · Internal server: the sync no longer stops when Windows holds a file for a moment (no app change)
- **Date:** 2026-12-13 · **Class:** Minor (fix, server programs only; the app and its version are unchanged) · **Owner's report:** `sync stopped: EPERM: operation not permitted, rename '…app-v2.html.part' -> '…app-v2.html'` after `3-sync.cmd`.
- **Cause:** on Windows, replacing a file is refused for a moment while another program holds it (the server handing it to a browser, the antivirus reading the new copy, the automatic sync at the same second). The sync gave up at the first refusal. Nothing was damaged: it stopped before any file was replaced.
- **Fix (`server/` in taxlens-src):** `sync-from-github.js` tries the replacement again for up to 15 seconds, writes its temporary copy under its own name (two syncs at once no longer share one), and removes a copy left by an earlier stopped sync. `activate.js` waits the same way. `taxlens-server.js` (publishing copy from the admin screen) tries again for up to 5 seconds without holding other requests, and answers 503 "the file is busy" instead of a misleading 413 if Windows never lets go.
- **Checks (simulated refusal on Linux, GitHub replaced by a local stand-in):** 5 refusals then success: every file updated, no temporary file left; never lets go: stops after 15 s with the reason, old file intact, no half file; a vault older than the one here is still kept; admin write: 200 after 3 refusals, 503 with the old file intact when it never lets go, server keeps answering; a signed release activates after 4 refusals. Not checked: Windows itself.
- **On the owner's PC:** `sync-from-github.js` and `activate.js` replaced in `Documents/TaxLens/server` (both were identical to the source). `taxlens-server.js` there was **not** replaced: it carries work in progress from another session (`tl-install.js`) that is not in the source yet; the server fix reaches the PC with the next delivery of that file.
- **IDs:** ADR-0027.

## CR-2026-377 · The user's seal no longer shows as a broken picture (202612131726)
- **Date:** 2026-12-13 · **Class:** Minor (fix) · **Owner's report:** two screenshots, the mark of the accounts of رشا and أحمد shown as a broken picture in the top bar.
- **Cause:** accounts named by a post (minister, head of an authority) show the body's seal, and the seal was fetched from the GitHub portal (`https://etax-taxlens.github.io/org/…`). Wherever that address is slow or out of reach (the internal server of ADR-0027 away from GitHub, a restricted network, Claude's built-in browser) the picture failed and the browser drew its broken-picture icon. In an ordinary browser on the portal the three files load (checked).
- **Fix:** the seal now comes from inside the app: the ministry's and the tax authority's are the ones already embedded for the sign-in page, the real-estate authority's is embedded beside them (`web/tl_usercard.js`). A mark that still fails gives way to the user's initial, in the top bar, the account menu and the home card (`web/tl_v2.js`). The print header and footer use the same embedded seals and hide a picture that cannot load (`web/tl_global.js`).
- **Checks:** local synthetic build with every outside address blocked: the three post accounts show their seal in the top bar and the menu, a personal name shows its initial, no request to the portal, and a picture that cannot load turns into the initial. Not checked: the owner's own device.
- **IDs:** FR-UX-64.

## CR-2026-376 · Admin publish bar for the security refresh; internal server live on the internet (202612131621)
- **Date:** 2026-12-13 · **Class:** Minor (app); server operations · **Approval:** «انشر تصليح شاشه الادارة» (16:21).
- **Admin:** the publish bar and «نشر التغييرات» showed only when the waiting message held a count, so the one-time security refresh of CR-2026-375 had no button; it now shows whenever something waits (`build/remote_admin.js`, `web/tl_admin2.js`). The refresh itself was published on 2026-12-13 15:58 (all 5 bundles carry the gate secret).
- **Internal server (ADR-0027, stage 5):** Tailscale Funnel open on the owner's PC; the sign-in gate is on. Fixed on the PC the same day: requests from the internet are recognised by proxy headers too (Tailscale rewrites Host), `/api/me` answers 200 before sign-in, `6-funnel.cmd` signs the computer in to Tailscale first and says when the address is already open.
- **Checks:** from outside the owner's network: data files 401 without sign-in, the signed app and start page 200, a wrong name and password refused, no request to GitHub; the owner signed in from a phone outside the network (16:21) and the server log shows the session, the vault and the data loading. Local: the publish bar test at three sizes; test_gate.py `fails []`.
- **IDs:** FR-ADM-22 (new); ADR-0027 status.

## CR-2026-375 · Internal server: sign-in gate and publishing to both (202612131532)
- **Date:** 2026-12-13 · **Class:** Architectural (hosting, trust boundary) · **Owner's request:** «انا مش عاوز انشر اي بيانات اونلاين في الاساس وعاوز استخدم سيرفر داخلي يكون عليه الكود والمنصة بالكامل وتتاح بعد كدة المنصة نفسها اونلاين» (14:11) · **Approvals:** design and decisions D1–D4 (14:36, 14:41, 14:55), «حمل وانشر» (15:29).
- **App:** on the internal server (`TL_SERVER_EDITION`), sign-in fetches one user's record, opens it, proves the bundle's gate secret and gets a session; the vault loads only then; sign-out and the 30-minute lock end the session (`build/unlock.js`). The GitHub edition signs in as before.
- **Admin:** publishing users gives every bundle a gate secret (`g`) and writes `access.gate` and `access.gw`; bundles without it are rebuilt once («تحديث أمان») (`build/remote_admin.js`; `build/build_single.js` the same for local builds).
- **Server (`taxlens-src/server/`, on the owner's PC):** stages 1–3 of ADR-0027: serving, gate and sessions, publishing copy for every GitHub write, sync every 15 minutes, signed-release activation, nothing for the internet before the gate, daily backup. Tailscale Funnel (stage 5) next.
- **Checks:** server/test_server.py (paths, GitHub-like answers, the real signed app opens with no request to GitHub), server/test_gate.py (gate, sessions, writes, attempt limit), activation of the real release and refusal of a changed byte or an unknown library; perm_user.py on the GitHub edition `fails []`; on the owner's PC the portal opened from 127.0.0.1:8787 with no request to GitHub and no console error.
- **IDs:** ADR-0027 (new), FR-AUTH-19, FR-AUTH-20 (new), RISK-36, RISK-37 (new), trust boundary 6, data-model (access.gate, access.gw, bundle g), integrations (internal server, Tailscale Funnel), runbook.

## CR-2026-374 · Update centre: reading the chart figures from a PDF works again (202612131432)
- Minor (fix) · `web/tl_update_center.js`. Owner's report: «✕ returnocrLib is not defined» while updating from «تحليل أسباب التحويل للفحص بالمنظومة V1.3».
- Cause: a missing space (`returnocrLib()` for `return ocrLib()`) entered with the security hardening that moved the image reader into the app's own library (CR-2026-311, 10 Dec). Since then every update that needed to read figures from a chart image stopped with that message. One character; no other place has the same slip (the sources were searched for it).
- Checks: local synthetic build under the app's own security policy: the reader's library, worker and core load from the app's library with their fingerprints, and it read «12,345», «67.8%» and «9,012» from a test image in 1.2 s (the language data was served from the repository's copy, since the test browser has no outside network). Not checked: the owner's real file on the live site.

## CR-2026-373 · Account menu redesigned (202612131401)
- Minor · FR-UX-64 (new). `web/tl_v2.js` (the menu), `web/tl_v2.css`, `web/tl_design.js` (dead entry removed), `web/tl_en3.js`. Display only: no key, vault or service change. Owner's request with a screenshot; an interactive preview was approved before the work («نفذه ويكون كده في كل المنصات»).
- Before: the name as a small grey line, eight square swatches with no names, an unstyled «تلقائي حسب الوقت» button, and actions in one list. Now: identity header; «المظهر» with round named swatches that apply without closing the menu; «الحساب والأمان» with fingerprint sign-in as a switch; sign-out apart; the version. A bottom sheet on phones. Media monitoring gets a colour choice like the other platforms (its default is unchanged).
- Differs from the approved preview in one point: the preview had a light / dark / auto control. Night mode was removed for everyone in CR-2026-336, and «تلقائي حسب الوقت» had done nothing since then, so the entry is removed instead of being rebuilt; bringing night mode back would be a separate change.
- Checks: local synthetic build, home screen and five platforms, desktop and phone, Arabic and English. Not checked: a real fingerprint device, a real phone.

## CR-2026-372 · Cinematic weekly chart: month labels no longer run over each other (202612131312)
- Minor · FR-STORY-14. `web/tl_cx.js`. Display only. Owner's report with two screenshots (English, «November · avg.» under «December · avg.»).
- Cause: each month's label is centred on its own weeks; a month with one or two weeks so far is narrower than its label, so at the start of every month the new label ran over the previous one (all three languages), and could run over the forecast label. Now a label that would touch the one before it drops to a second line.
- Checks: local synthetic build with a two-week last month, Arabic, English and French, the weekly and forecast shots: no two labels intersect. Not checked: the real figures.

## CR-2026-371 · Story voice loads faster, the opening keeps its voice, three cinematic scenes reworked (202612131243)
- Minor · FR-STORY-15 (new; first written as FR-STORY-14, an ID already in use, renumbered in CR-2026-375). `web/tl_story.js` (voice file loading, spoken opening), `web/tl_story_i18n.js`, `web/tl_cx.js` (world, river, appointments, edition note), `web/tl_hellomgr.js`, `build/remote_admin.js` (the recorder reads the newest file and refreshes the session copy). No key, vault or service change; the flags are the ones already in the app's world data. Owner's report and request.
- Why the opening was silent: its spoken line carried today's date, and a recording is tied to the exact line, so the day after recording it no longer matched. The spoken opening now has no date (owner's choice); the dates stay on screen. The opening line needs one new recording in each language.
- Why the voice was slow: the 2 to 5 MB file was downloaded in full on every opening, the admin through the slower API first, with a retry after 8 seconds. It is now revalidated instead of re-downloaded, kept for the session, given 30 seconds, and a waiting label shows.
- Scenes: «من العالم لمصر» lists up to eight countries by flag with a stream from each into Cairo (far countries used to fall outside the frame); «نهر المتحصلات» is redrawn; the internal/external note is gone from every shot; the appointment row names no longer run under their bars.
- Checks: local synthetic build only (frames in Arabic and English, no page error). Not checked: timing and sound on the live site.

## CR-2026-370 · Media monitoring in the unified menu (202612130101)
- Minor · FR-MON-07 (new), FR-UX-28, FR-UX-62. `web/tl_v2.js` (its views in the side menu), `web/tl_im_nav.js`, `web/tl_im_shell.css`, `web/tl_im_page.js`, `web/tl_mglass.js`, `web/tl_global.js` (breadcrumb), `web/tl_perm.js`, `build/remote_admin.js`. Display only: no key, vault, monitoring or service change. Owner's request («بنفس المنهجية»), released on his instruction to finish and publish.
- Media monitoring had no side menu. Its five views now sit in it as two sections (overview and analyses), with the view buttons above the page and the phone dock, as in the other platforms; its own row of view tabs gives way, and its breadcrumb keeps the view and topic. The admin can switch off each view, the story button and the ask button per user.
- Checks (local synthetic build): the five views on desktop and phone with no page error; the permission test; English left no Arabic on the five views. Not checked: the views with live monitoring data (the test build has no connection), a real device.

## CR-2026-369 · Payroll joins the unified design (202612130049)
- Minor · FR-PAY-03 (new), FR-UX-28, FR-UX-62. `web/tl_im_nav.js`, `web/tl_im_head.css`, `web/tl_im_tidy.js`, `web/tl_im_page.js`, `web/tl_mglass.js`, `web/tl_perm.js`, `web/tl_en3.js`, `build/remote_admin.js`; test bed: `design/cinematic-form/tests/mk_fixture_pay.js` and a super test administrator option in `build_local.sh`. Display only: no key, vault or service change. Owner's request («بنفس المنهجية»), released on his instruction to finish and publish.
- Payroll's 12 views now sit in the six-section menu (five sections, no reports page), with the compact header, the views as buttons, the phone dock and the shared page motion, laid out like Facilitation (it shares its page structure). The admin can switch off any of its 12 views, 29 analyses and 2 buttons per user. Ten missing English strings and five sentence rules were added. Payroll stays visible only to the super administrator.
- Checks (local synthetic build with invented payroll figures): 24 screenshots of the 12 views on desktop and phone with no page error; the permission test on desktop and phone; English left no Arabic on the 12 views. Not checked: real figures, a real device.

## CR-2026-368 · Real-estate tax joins the unified design of Transactions and Facilitation (202612130024)
- Minor · FR-RETA-03 (new), FR-UX-28, FR-UX-62. `web/tl_im_nav.js`, `web/tl_im_head.css`, `web/tl_im_tidy.js`, `web/tl_im_page.js`, `web/tl_perm.js`, `web/tl_en3.js`, `web/tl_more.js`, `build/remote_admin.js`. Display only: no key, vault or service change. Owner's request («بنفس المنهجية»), released on his instruction to finish and publish.
- Real-estate tax now has the six-section menu over its 16 views, the compact header, the views as buttons, the phone dock and the shared page motion (its own card entrance is stilled so motion does not double). The admin can switch off any of its 16 views, 87 analyses and 6 buttons per user, as in the other two. English goes through the portal's switch: 35 missing strings and four sentence rules were added (governorates inside sentences use the portal's names), and the guided tour now reads in English too. A falling figure in the header showed as «+-»; it now shows its sign.
- The platform stays closed to every user, as before (CR-2026-061); opening it is the owner's decision. Before it opens, the stop seen when it is opened from a direct link right after sign-in is to be fixed.
- Checks (local synthetic build, platform opened for the test only): 32 screenshots of the 16 views on desktop and phone with no overflow or page error; the permission test hid a view, three analyses and three buttons on desktop and phone and moved the menu count; English left no Arabic on the 16 views except three action titles typed by users, and switching back to Arabic restored every text. Not checked: real figures, a real device.

## CR-2026-367 · Libraries load from the portal first, jsDelivr second (202612122303)
- Architectural · ADR-0026 (new), FR-AUTH-08, RISK-35 (new). `build/build_single.js` (loader sources), `.github/workflows/release.yml` (portal check), `tools/ci_test.sh`; portal repository `etax-taxlens/etax-taxlens.github.io` gains `lib/` (20 files, 13 MB). Approved by the owner («انشر»), free of cost.
- The app's libraries were in practice served by jsDelivr alone: the raw.githubusercontent.com fallback is refused by browsers as script, and jsDelivr does not support GitHub packages over 50 MB while this repository holds about 270 MB, so a refusal (seen once) would stop charts, maps and reports for everyone. The same files, with the same names and SRI hashes, are now on the portal; when the app runs on the portal it loads them from there first (same origin, so no new host and no CSP change), then from jsDelivr, then raw. The release stops before signing if a library the new app names is missing on the portal or differs from the build.
- Checks: all 20 libraries load from https://etax-taxlens.github.io/lib/ with their SRI hashes and the right content types (17 application/javascript, 3 text/css), checked from the portal page itself; `tools/ci_test.sh` passes (139 + 67 steps, 0 page errors, 0 CSP blocks); the release check lists exactly the 20 files the app names. Not checked: the app falling back to jsDelivr while the portal copy is unreachable, on a live device.

## CR-2026-366 · Free backup of the chat database from the admin screen; Google Maps capped under its free use (202612122229)
- Major · FR-ADM-21 (new; first written as FR-ADM-19, an ID already in use, renumbered in CR-2026-375), RISK-34 (new), RISK-04. `build/remote_admin.js`; Supabase migration `backend/supabase/migrations/20261212b_admin_backup.sql` (functions `tl_backup_export`, `tl_backup_restore`, `tl_backup_tables`); no new host or service. The owner decided not to pay for any service, so the chat database stays on the Supabase Free plan, which keeps no backups.
- «إدارة المنصة» → «المنصة» has a card «نسخة احتياطية للمحادثات»: «نزّل نسخة دلوقتي» calls `tl_backup_export` and saves one file, encrypted with the admin key (AES-GCM, gzip), on the admin's device; «استرجع من نسخة» decrypts such a file, shows what it holds, and after confirmation calls `tl_backup_restore`, which inserts only rows that are missing (`ON CONFLICT DO NOTHING`, identity ids kept and sequences moved past them), so an old copy can never undo newer work. Both functions refuse anyone who is not an active admin; anon has no right to call them. The card says when this device last made a copy and asks for a new one after seven days. Exported: messages, tasks, channels, channel members, members, reads, reactions, pins, targets and the monitoring tables (about 2 MB today); not exported: presence, temporary staging and progress rows, and the ingest key hashes.
- Google Maps: the key's project (Egypt Tax Map Pilot) already had daily caps of 322 on map loads, Geocoding and Places autocomplete and details, under Google's 10,000 free uses a month per service; the one cap left above that, the unused Maps Grounding Widget (1,000 a day), was set to 0. A copied key can therefore stop the map for the rest of a day but cannot cause a bill.
- Checks: on the live database, inside a transaction that was rolled back, as the owner's account: the export holds every table (19 messages, 1,806 monitoring items, 3,094 video stats; 2 MB); restoring it adds nothing; after deleting two messages, five video stats and a channel member, restoring brings back exactly those; the message id sequence stays ahead; an active non-admin account gets «admin only»; anon has no execute right. In the local test build with a stand-in database: the downloaded file holds only app, v, at, iv, ct, z and none of the message text, restoring it sends the same content back, a damaged file is refused with «الملف مش بيتفك بمفتاح الأدمن ده»; `tools/ci_test.sh` passes. Not checked: a download and restore from the owner's own admin session against the live database.

## CR-2026-365 · Show/hide button on every password field; 12 characters wherever a password is set; unsigned 3D loader and old backup removed (202612122154)
- Minor · FR-AUTH-18 (new), FR-AUTH-09, NFR-REL-01, RISK-19. `web/tl_pweye.js` (new), `web/index.html`, `build/remote_admin.js`, `web/admin.js`, `web/tl_launch.js`; in this repository `backup/` removed and the docs below. The owner asked for the eye that shows what was typed in the password field, built to the usual standards, and approved the fixes from the security test of 12 December (he decided not to rotate the platform keys or change passwords).
- The eye: every password field gets a button inside it (sign-in, the change-password dialog, the biometric confirmation, admin key fields, also fields added later). It is a real button with a fixed name «إظهار كلمة السر» and aria-pressed, a 40 px target, a visible focus ring and a polite announcement; it keeps the focus and the caret in the field and never submits. The password is hidden again before any button acts (so «دخول» always sends from a hidden field), on Enter, when the page is hidden and a minute after the last keystroke. Spell-check and auto-correct are off on these fields so a shown password does not go to a spelling service. Following NIST SP 800-63B, WCAG 2.2 and the GOV.UK password pattern.
- 12 characters: the admin's edit of a password, a new user and queued change requests now need 12 characters like the user's own change (the admin field said 8, and requests of 8 were applied); a shorter request is refused with a message and the user sends a longer one. Existing passwords are not changed.
- The launch scene requested `launch3d.js` from the repository's raw main, outside the signed app; the file never existed, so the request is removed and the scene runs as it always did. `backup/` is removed from the tree: its app copy is unsigned, which the portal refuses, and its vault held older bundles and plain notices (it stays in Git history). The Google Maps key is no longer written in `docs/architecture/source-map.md`. The admin banner «تحديث أمان بانتظار النشر» now reads the bundles of the latest published vault when the screen refreshes, not the copy loaded at sign-in.
- Checks: in a local test build (fake users and keys) on both sign-in designs the eye sits inside the field on the right, toggles by mouse and by Tab + Space, keeps the caret, announces the state, turns the field back to a password on «دخول», and sign-in works; the change-password dialog shows three eyes; `tools/ci_test.sh` passes (139 + 67 steps, 0 page errors, 0 CSP blocks). Not checked: the 12-character refusal of a real queued request, and the banner on the owner's own session.

## CR-2026-364 · Permissions item by item, per group with member exceptions (202612121636)
- **Date:** 2026-12-12 · **Class:** Major (who sees what; no key or encryption change) · **Owner's request:** every screen, analysis, map, tab and button of each platform and the home screen as choices per user, grouped by kind (15:25) · **Approval:** «أنا موافق علي ترشيحه» with Payroll, Media Monitoring and Real Estate left as they are (15:27), «اعمل كل التعديلات الاول» (16:11), «انشر» (16:33).
- **List:** `web/tl_perm.js` names 164 items of Transactions, Facilitation and the home screen in four kinds (tabs, maps, analyses, buttons) and hides what is off for the user: pages (and their menu entries), analyses and maps inside pages, the story, the weekly report, the export slots and home buttons; a link to a switched-off page opens the first page offered. Analyses are matched by title; a title that no longer matches leaves the card visible.
- **Admin:** each group has «🔒 صلاحيات المجموعة» (`access.groups[g].off`); the user editor shows the same list following the group, with «استثناء» on each difference (`xo` in the sealed directory); analyses come page by page with the count that is off. Users saved before keep what they saw. `build/remote_admin.js`, `web/tl_home2.js`, `web/tl_reports.js`, `web/tl_stage.js`.
- **Security:** display only; the figures stay sealed with each platform's key (rule 2). The item ids that are off for a group are in the published users file next to the group names; no figures.
- **Checks:** local build, synthetic data, throwaway accounts: perm_admin, perm_user (1280×800, 480×760, 800×1280), tidy1, tidy1_admin, tidy2_reports, tidy3_stage `fails []`.
- **IDs:** FR-ADM-20, FR-UX-62, FR-UX-63 (new); data-model (access.groups off, directory xo, bundle x).

## CR-2026-363 · Every downloaded story video carries one stamp: platform - language - data date (202612121559)
- Minor · FR-STORY-07. `web/tl_studio.js`, `web/tl_render.js`. The owner asked that the file name be the platform, the language and the date, as the stamp on every file that is downloaded, and approved the proposal made with it. The name is now «platform - language - date».mp4 with the platform named in the video's language (التصرفات العقارية / Real Estate Transactions / Transactions immobilières, and so on), and the date is the platform's last data day rather than the day of the download, so the receiver knows how recent the figures are (the latest platform for the leadership story and the film; the download day only when no data date is known). The internal edition of a story with money figures (Transactions, leadership) ends in «- داخلية» / «- Internal» / «- Interne», so it cannot be taken for the external one; the other words (سينمائي، طولي، جودة عالية، مختصرة) are dropped, and a browser numbers two same-day files itself. The same stamp is written inside the MP4 (title, date, comment, tool in an iTunes-style metadata box, chunk offsets moved by its size), so it stays when the file is renamed; any unexpected file structure leaves the video as it was.
- Checks: the names for all four stories, three languages and two editions read in the local synthetic build; the stamp written into a fast-start MP4 with video and audio is read back by ffprobe (title, date, comment, encoder), every decoded frame is identical to the original, a file that already has metadata or is not an MP4 is left unchanged, and the same function runs in Chrome; `tools/ci_test.sh` passes. Not checked: a full video made in the Studio on the owner's device with the new name.

## CR-2026-362 · Vault signature required (strict mode) (202612121520)
- Architectural (encryption and keys) · ADR-0023 (status), RISK-33 (strict), FR-AUTH-17. `web/tl_seal.js`: `STRICT` on outside 127.0.0.1/localhost and `MINSEQ` 13, so an unsigned vault is refused everywhere and a new device refuses a vault older than `seq` 13. A local test can force strict mode with `localStorage.tl_vstrict_test = '1'`; nothing can turn it off. Precondition checked on the live vault before the release: `seq` 13 with a signature and every bundle with `vk` (after the owner's user publish of 12 Dec); the owner's own sign-in at 15:07 opened the signed vault, which in transition mode already requires a valid signature once the bundle carries the key. Checked locally in strict mode: an unsigned vault on a new device is refused with the message; a signed vault with `seq` 13 signs in and pins the key; a changed `logUrl` is refused on a new device and on a pinned device the last good copy is used. Platform test 139 + 67 steps passed locally and in the release workflow.

## CR-2026-361 · The cinematic story form in English and French (202612121514)
- Minor · FR-STORY-13, FR-STORY-05. `web/tl_cx.js`, `web/tl_story_i18n.js`. Second half of the owner's request to make the stories ready in Arabic, English and French in both forms. The cinematic form (Transactions, Facilitation, leadership) was Arabic only; it now plays in English and French. It already used the story's scenes, so the narration and its recordings are the localized ones made in CR-2026-357 and recorded on the owner's session. What the film writes on screen is translated at the moment it is written: titles, labels, chart axes, units and the chapter line, from one table of about 200 phrases (French made from the English), with governorate, country, activity and month names taken from the story's own tables; an Arabic name with no translation is left whole rather than half translated. Dates and periods use English and French month names (short ones on the chart axis). Layout keeps the Arabic composition: text blocks keep their right anchor and edge, sequences read left to right (the citizen's journey, the application journey, the news tiles, title reveals), bars start from the label side, svg labels keep their positions, French gets a space before the colon, and a block too wide for its column is scaled down once when its shot first appears. A few English words were shortened to fit their boxes (offices, Due / Active, the internal-edition tag). The leadership summary label «إجمالي النماذج» is now translated in the classic form too.
- Checks on the local synthetic build: every shot of the three stories drawn in English and French and reviewed as contact sheets; a frame-by-frame sweep in both languages, internal and external editions, with no shot in error, no money words in the external edition, nothing left in Arabic on the film when activity codes are present, and the same frame time as Arabic (17–20 ms); the Arabic film pixel-identical to before on every Transactions and Facilitation shot; `cx_p3.py`, `cx_p5.py`, `cx_p6.py`, the new `cx_lang.py` and `cx_p8.py`, and `tools/ci_test.sh` pass. Not checked: real figures and real activity titles (they come with the owner's encrypted data; the test data has no activity codes, so the test supplies them), and playback on the owner's computer.

## CR-2026-360 · Reports page for screen-limited users, export and data-status switches (202612121509)
- **Date:** 2026-12-12 · **Class:** Minor · **Owner's request:** «انا مش لاقي تبويب التقارير في التصرفات», «زرار تصدير في التسهيلات محتاج يتشال من احمد ورشا», «وزرار حالة البيانات يتشال من عند رشا واحمد» (14:36–14:40) · **Approval:** «انشر» (15:08).
- **Reports page:** «التقارير والبيانات» stays visible for users with a screen list (Transactions `reports`, Facilitation `s20`) (`web/tl_more.js`).
- **Switches:** «تصدير / طباعة» (Facilitation, `simp_print`) and «حالة البيانات» (`datastatus`) in the admin user editor, ticked by default; unticked hides the export controls in Facilitation and the data-status link (`build/remote_admin.js`, `web/tl_more.js`, `web/tl_im_tidy.js`, `web/tl_reports.js`, `web/tl_home2.js`). Display switches only: the weekly Excel files stay sealed with the Facilitation key; a separate key would be an Architectural change for the owner to decide.
- **Layout:** header number labels wrap instead of «…»; the card list sits under the lead blocks (`web/tl_im_tidy.js`, `web/tl_stage.js`).
- **Checks:** local build, synthetic data, throwaway accounts: tidy1 (1280×800, 800×1280, 1440×900), tidy1_admin, tidy2_reports, tidy3_stage `fails []`.
- **IDs:** FR-UX-61, FR-ADM-19 (new); FR-ADM-18 (renumbered from a duplicate FR-ADM-16).

## CR-2026-359 · Rename a group and delete an empty group from the admin screen (202612121458)
- Minor · FR-ADM-18 (new; first written as FR-ADM-16, an ID already in use, renumbered in CR-2026-360), runbook. `build/remote_admin.js`: each group card has a name field with «غيّر الاسم» (the code stays) and «احذف المجموعة» with a second-click confirmation, enabled only for a group with no members and never for the group with code `admin` (the one that grants «إدارة المنصة»). Both wait for «نشر التغييرات». Asked by the owner on 12 Dec 2026 so his group shows as «admin» without losing administration: a group added from the screen cannot carry the admin flag, and moving a user to another group resets their platforms and flags to that group's defaults (now in the runbook). Same day, data changes made with the owner in the admin screen: group `sysadmin` («admin») added and left empty; fouad kept in `admin`; ramy and rasha moved to `top` («الادارة العليا») with their platforms, monitoring and screens unchanged; the users publish gave every bundle the vault signing key, so the live vault is now signed (ADR-0023). Checked locally: rename and delete published and signed; the admin group has no delete button; a group with members cannot be deleted. Platform test 139 + 67 steps passed locally and in the release workflow.

## CR-2026-358 · Shorter page header on tablet and desktop, and accessibility fixes (202612121422)
- **Date:** 2026-12-12 · **Class:** Minor · **Owner's approval:** «اعمل كل المطلوب هنا» (08:38) and «انشر» (14:17).
- **Header (Transactions and Facilitation, outside the phone shell):** the second title that repeats the system's name goes; the Transactions last-week sentence shows on the leaders and summary pages only; the period line stays. Transactions pages start about 134px higher, Facilitation about 60px (at 1440x900 weekly 1.4 → 1.2 screens, Facilitation leaders 2.3 → 2.0).
- **Accessibility:** an automated check (axe-core 4.14, WCAG 2.1 A and AA rules, `design/interface-tidy/tests/a11y.py`) on the local test build found names without their visible words (search, map full screen), sideways-scrolling tables and indicator rows with no keyboard access, a slider and icon-only buttons with no name. Fixed with names only, in Arabic and English (`web/tl_im_tidy.js`, `web/tl_mapfs.js`, `web/tl_en5.js`). Last run: 0 findings on 35 pages at 1440x900 and 800x1280. Screen readers themselves were not used.
- **Side menu:** the section buttons drawn twice (visible on top of the menu in Facilitation) are reported on the status board for the session that owns the menu; not changed here.
- **IDs:** FR-UX-59, FR-UX-60 (new).
- **Verified:** qa4 at 1440x900 and 1280x800 0 faults; tidy1, tidy2, tidy3 and the English sweep `fails []` (again after merging CR-2026-357). Release by the workflow: `verify_build.sh` IDENTICAL, signatures valid against the release key.

## CR-2026-357 · Story narration reviewed in three languages: English polished, French rewritten from the English, figures at screen precision (202612120921)
- Minor · FR-STORY-05, FR-STORY-03, FR-STORY-13. `web/tl_story_i18n.js`, `web/tl_storymap.js`. The owner asked for the stories to be reviewed and recorded in Arabic, English and French, the French taken from the English, in both forms, and made ready. The Arabic text is unchanged, so its recordings stay valid. English and French: figures at the precision the screen shows, as the Arabic does since CR-2026-285 (68,200 / 68 200 instead of «68.2 thousand» / «68,2 mille», 1.84 billion instead of 1.8); «about» / «environ» only for a rounded figure and once per sentence; a capital at the start of each sentence; separators on every figure (4,068 of 4,730). French rewritten as a translation of the English, with French place forms (du Caire, au Caire, d'Alexandrie), «de» before «livres» after million and milliard, a space before % and the high punctuation, and «» around activity and sector names. The apostrophes of the 419 French ISIC activity titles were stored as a hidden control character (\x92) and are restored. Gaps against the Arabic are closed: the bookings map scene (ap_map) is now in English and French, «m_world» names the three largest nationalities, «trend» says the share of the record, the leadership summary label «النماذج» is translated. French figures on the story screen are written in French style (4 731, 1,70 milliard, 92 %) by a small layer on the story screen, counters and exports included.
- Checks on the local synthetic build: narration texts of the Transactions, Facilitation, leadership stories and the night film read in all three languages (same scene lists in every language except the two Arabic-only lines of the minister's tour); the classic stories played scene by scene in English and French with no page error; French stills reviewed; the Arabic texts are identical to before (same scenes, same characters); `cx_p3.py`, `cx_p5.py`, `cx_p6.py` and `tools/ci_test.sh` pass. Activity names in the test data have no codes, so their English and French titles were not seen; on real data the codes come with the encrypted activities file. Not checked: the narration with real figures (the recording runs on the owner's session after release). The cinematic form in English and French is a later stage; it plays the same recordings.

## CR-2026-356 · «لوحة في شاشة» for the leaders pages of Transactions and Facilitation (202612120803)
- **Date:** 2026-12-12 · **Class:** Minor · **Owner's approval:** «انشر» (08:02), on the page-density mix he approved at 02:10.
- **What changed:** a new `web/tl_board.js`. On a page area 760px or wider (outside the phone shell) each leaders page becomes a grid: the big number, a little smaller, beside the weekly chart at the top; the leadership brief and the indicator tiles across below. Layout only; print and narrower screens keep the long page.
- **Height in screens (before → after):** Transactions 2.3 → 1.9 at 1440x900 and 2.6 → 2.4 at 1280x800; Facilitation 2.3 → 2.1 and 2.7 → 2.6. Most of the rest is the shared page header above the cards.
- **Also in this release:** the QA matrix script `design/interface-tidy/tests/qa4.py` and its results (design folder only).
- **IDs:** FR-UX-58 (new).
- **Verified:** local, synthetic data: qa4 at 1280x800 (stand-in account) and 1440x900 (comparison account) 0 faults, `tidy1.py` `fails []`. Release by the workflow: `verify_build.sh` IDENTICAL, signatures valid against the release key.

## CR-2026-355 · Interface tidy for tablet and desktop, stage 3: «قايمة ومسرح» on the analysis pages (202612120520)
- **Date:** 2026-12-12 · **Class:** Major · **Owner's approval:** «انشر» (05:13), on the page-density mix he approved at 02:10.
- **What changed (Transactions and Facilitation, 700px and wider):** a new `web/tl_stage.js`. On a page with three or more titled cards, a list of the cards sits at the top and one card is on the stage, full width; «الكل» brings back the long page (kept for the session) and the chosen card is kept per page. Untitled cards (indicator tiles, lead strips) always stay, so the executive summary reads as a board with one card large. Print shows every card; phones are unchanged. Staged: Transactions summary, weekly, monthly, channels, foreigners, reasons; Facilitation s2, s3, s4, s6, s8, s10, s14. «افتح الجدول» on the reports page brings a staged card onto the stage.
- **Height at 1440x900, in screens (before → after):** summary 4.1 → 1.9, weekly 4.8 → 1.4, Facilitation s14 3.6 → 1.6, s4 3.1 → 1.4, s10 3.0 → 1.4.
- **IDs:** FR-UX-57 (new).
- **Verified:** local, synthetic data, stand-in and comparison accounts: `tidy3_stage.py` at 1440x900, 1280x800, 800x1280 (every card picked and its charts drawn, «الكل» and back, print) and 390x800 (no list): `fails []`; `tidy1.py`, `tidy2_reports.py` and the English sweep `fails []` after merging CR-2026-353. Release by the workflow: `verify_build.sh` IDENTICAL, signatures valid against the release key.

## CR-2026-354 · Interface tidy for tablet and desktop, stage 2: «التقارير والبيانات» page and «عرض كامل» (202612120410)
- **Date:** 2026-12-12 · **Class:** Major · **Owner's approval:** «مش هنقفله خالص وانشر» (04:10).
- **What changed (Transactions and Facilitation):** a new `web/tl_reports.js` draws a «التقارير والبيانات» page in each system (a tab and page in Transactions, pane s20 in Facilitation, the menu's reports section). Each report has its name, a short description, its period and one action calling the system's own handler (`TSRF_REPORT`, `TL_SIMPR_OPEN`, `TL_SIMPR20_OPEN`): files, formats and permission checks are unchanged. Card Excel downloads stay on their card; the page lists them and opens the card. On tablet and desktop the toolbar's «التقرير» and Facilitation's two weekly report buttons leave the pages; «تصدير» stays. Charts: «عرض كبير» is now «عرض كامل» and follows a tablet rotation while open.
- **Also recorded:** the owner decided not to lock Media Monitoring on the server (ADR-0025 §4, RISK-12 accepted). The prepared server files stay in the source, not deployed.
- **IDs:** FR-UX-55, FR-UX-56 (new; first written as FR-UX-53/54, which CR-2026-353 had taken); ADR-0025, RISK-12 (updated).
- **Verified:** local, synthetic data, stand-in and comparison accounts: `tidy2_reports.py` and `tidy1.py` at 800x1280, 1280x800, 1440x900 `fails []`; English sweep `fails []`; charts test cht11: only its timing check fails, the same as before the change. Release by the workflow: `verify_build.sh` IDENTICAL, signatures valid against the release key.

## CR-2026-353 · The home page waits for its own design: no older home after a remembered sign-in, the update reload or coming back from a system (202612120403)
- Minor · FR-UX-53 (new), FR-UX-29, FR-UX-21, FR-UX-07. `web/tl_im_type.css`, `web/tl_im_home.js`, `web/tl_lux.js`. After CR-2026-352 the owner, on Chrome on his computer, still saw an older home page before the home of the design. Measured locally: he signs in with «تذكرني», so the sign-in screen is skipped and the zoom of CR-2026-352 never runs; the home of the design (`tl_im_home.js`) is drawn over the older home (`tl_home2.js`) on a 600 ms timer, so the older home pages showed for about 0.4 to 1 s after a remembered sign-in and after the update reload, and could show on coming back from a system (the design's home is removed when the page is hidden). The design's home also read its figures from the older cards while `tl_lux.js` was still counting them up, and drew itself again with the half-way figures (a figure went 1.84, then 1.69). Fix: the home page is kept out of sight until the design's home is on (`#tl-home.im-b-on`), for 2.5 s at most, by a style in `<head>` that also holds under reduced motion; the design's home is drawn in the same turn the page is shown and retried quickly until it is on; the older cards are not counted under the design.
- Checks on the local synthetic build: remembered sign-in and update reload at normal speed, with the processor slowed 4 times and with reduced motion: no older home is painted, the design's home comes 0.4 to 0.6 s after the page under the top bar, figures do not restart; coming back from Transactions and switching to English show the design's home in every frame; the sign-in and zoom, biometric, menu, header, story and page-motion tests, the reduced-motion check and `tools/ci_test.sh` pass. Not checked: the owner's Chrome and a real phone; a user of the design with no system cards waits 2.5 s on the home page, then sees the older home.

## CR-2026-352 · Motion back in the design: the sign-in letters are drawn again, and the zoom after sign-in covers the change to the home page (202612120326)
- Minor · FR-UX-45, FR-UX-42, FR-UX-07, FR-UX-17. `web/tl_motion.js`, `web/tl_im_motion.js`, `web/tl_lux.js`. The owner saw, after signing in, an older home page for a moment before the home of the design, and the letters of «TAX Lens» on the sign-in screen appearing slowly and unevenly. Cause: the older motion layer (`tl_motion.js`) puts `tl-still` on the page, a rule that cuts every CSS transition and animation to almost nothing, whenever its `off()` is true, and since CR-2026-339 `off()` is also true for the design. Until CR-2026-345 the design flag was set after this layer had loaded, so the class never came on; CR-2026-345 moved the flag into `<head>`, and from then on the class was on from the first paint. The letters lost their drawing and popped in one by one at their delays (about 2 s), and the zoom into the letter T after sign-in ended at once (about 80 ms instead of about 1 s), so the home pages of the older designs showed while the design's home was being built. Fix: `tl-still` follows only the device's reduced-motion setting and the user's motion switch; the older layer's own effects still stand down for the design through `off()`, as CR-2026-339 intended. Also: the count-up of the design (`TL_IM.tween`) and of the home cards (`tl_lux.js`) read one frame time earlier than their start on a busy machine and showed a negative figure for a frame (−0.68 billion); both now start at zero.
- Checks on the local synthetic build: the letters are drawn stroke then fill at 60 frames per second; after sign-in the zoom covers the screen until the design's home is in place, at normal speed and with the processor slowed 4 and 6 times, wide and on a phone, with no negative figure; the same watch on the published code saw negative figures and the older home uncovered three times. Device reduced motion and the user's switch still stop the letters; the design switched off is unchanged. The sign-in, zoom, biometric, menu, dock, header, story and page-motion tests and `tools/ci_test.sh` pass. Not checked: the owner's machine and a real phone.

## CR-2026-351 · Media Monitoring gets a platform key of its own (202612120312)
- **Date:** 2026-12-12 · **Class:** Architectural · **Owner's approval:** «نفذ مفتاح الرصد» (02:28) and «انشر» (03:12).
- **What changed:** «الرصد الإعلامي» is a fifth platform in the admin screen; its key is made at the publish that turns it on and kept in the pk box. The card «فعّل مفتاح الرصد» ticks everyone who sees Monitoring today and waits for the owner to untick and publish (no automatic publish during that step). Once `access.mk` is set, sign-in gives no Monitoring to a non-admin without the key. Nothing changes until the owner presses the button.
- **Server side:** `provision.ts` and migration `20261212_monitoring_key.sql` are in the source but NOT deployed; that step waits for the owner's word (ADR-0025 §4).
- **IDs:** FR-ADM-17 (new), FR-MON-01, ADR-0025 (new), RISK-12.
- **Verified:** local end-to-end test with a stand-in for GitHub (`monkey1.py`: activation, cancel, unticking two users, publish, key box holds a 256-bit key, then who is offered Monitoring) `fails []`; admin regression tests adm_s4, adm_s8, tidy1_admin `fails []`.

## CR-2026-350 · Interface tidy for tablet and desktop, stage 1: one way in to ask, one data date, four hide switches, the weekly story under analyses, the lookup leaves Facilitation (202612120248)
- **Date:** 2026-12-12 · **Class:** Major · **Owner's approval:** «موافق نفذ وانشر» (12 Dec 02:13) on the brief "Tablet and desktop interface refinement".
- **What changed (Transactions and Facilitation only):** a new layer `web/tl_im_tidy.js` hides, and never rebuilds: the repeated ways in to «اسأل البيانات» (the header's stays), the repeated data dates (the header chip stays; on an upright tablet the page's own pill), the lines «آخر بيانات…» and «الشاشة بتتحدث لوحدها…» and the «المصدر» footer on screen (a late-data warning and the printed source stay). Four per-user switches in the permissions matrix: «منصتي», «القراءة التحليلية», «تحديث البيانات», «أدوات المنصة» (interface only, not keys). «قصة الأسبوع» moves under «التحليلات». The registration-number lookup screen (`web/simp_lookup.js`, pane s15) is removed from Facilitation; an old link opens the first page.
- **Not changed:** data, calculations, report formats, keys, the phone layout (under 700px), Media Monitoring and Payroll. The published blind-index files are still produced (the activity search and the e-invoice tab use the same shards).
- **IDs:** FR-UX-51, FR-UX-52, FR-ADM-16 (new); FR-SIMP-02 (retired), FR-SIMP-05 (reworded); ADR-0007 and ADR-0015 unchanged in substance.
- **Verified:** local build with synthetic data and throwaway accounts standing in for the two users plus a comparison account: `tidy1.py` at 800x1280, 1280x800, 1440x900 for the three accounts and at 390x800: `fails []`; the same test fails on the build before the change; `tidy1_admin.py` `fails []`; English sweep `fails []`. Release by the workflow (ADR-0020): `verify_build.sh` IDENTICAL, published app identical to the local build, signature valid against the release key.
- **Open:** the owner unticks the four switches for the two users in the admin screen and publishes users. Monitoring gets a platform key of its own in a separate change (ADR-0025). Real tablets were not used: sizes are emulated.

## CR-2026-349 · A system's story is played from the glass menu, the phone sheet and the home page; its button leaves the system pages (202612120156)
- Minor · FR-UX-50 (new), FR-UX-46, FR-UX-48, FR-STORY-01. `web/tl_im_side.js`, `web/tl_im_dock.js`, `web/tl_im_head.css`. The owner asked that the menu's «قصة الأسبوع» card become the story of each system and that the story button be taken off the system pages; asked where the story should then be opened from, he chose the menu card and the home page, and chose to leave the admin's weekly reminder as it is. The card at the foot of the glass menu is now «الحكاية»: it shows where the user may play the open system's story and plays it (it used to open the «قصة الأسبوع» view, which stays in the list of views). On phones, where the glass menu is not shown, the lens sheet offers the same as a tile. Under the design the story button is hidden on every system page (the header toolbar is built around its place, so it is hidden by a style, not removed); the home cards keep their story link, and the leadership story button, the story studio and the reminder are untouched. With the design off, the pages are as before. No change to the story itself, its permission, data, keys or hosts.
- Checks: `design/phone-layout/tests/story.py` on the local synthetic build (card plays the story at 1440px and 950px, tile plays it at 390px, no story button on the pages of Transactions and Facilitation, home links present, design off unchanged), with the menu, dock, header and page-motion tests and `tools/ci_test.sh`. Not checked: the real-estate tax and payroll pages (they do not open on test data), a real phone.

## CR-2026-348 · Page layout, stage 2: compact header and a floating row of view chips for Transactions and Facilitation (202612120107)
- Major · FR-UX-49 (new), FR-UX-48, FR-UX-28. `web/tl_im_head.css` (new, styles only), `web/index.html`. Second stage of the layout the owner approved from the interactive preview; he asked to continue and release it, and decided that payroll, real-estate tax and monitoring are not to be done now (stage 3 is shelved). The system's three or four figures share one card on one line with the red rule on top (it was under the title); from 1181px the title and the card sit side by side, so the header is one band; on phones the title and the data date share a line, and the breadcrumb is hidden wherever the phone shell runs (wide screens keep it, as he chose). The views of the open section are chips in a floating pill that sticks under the top bar. On phones nothing could stick: sideways overflow was `hidden` on `<body>` and on the system's section, which makes each a scroll container that never scrolls; they now use `clip` there (browsers without it keep `hidden` and simply do not stick). On a phone the header went from 413px to 221px and the content starts 282px higher. Checked on the local build (`design/phone-layout/tests/head.py`): both systems at 390×800, 1100×800 and 1440×900 (figures on one line, nothing clipped, chips stuck at 72px and 76px after scrolling, the second chip opens its view), English at 390 and 1440, 932×430, 820×1100, the full-screen maps stay above the chips, Media Monitoring unchanged; dock, side-menu, page-motion and sign-in regressions; platform test 138 + 66 steps. Not yet seen on a real phone or on the live platform with real data.

## CR-2026-347 · Phone layout, stage 1: navy glass dock with a sliding white tab; one sheet for search, ask and tools instead of floating buttons (202612120030)
- Major · FR-UX-48 (new), FR-UX-34, FR-UX-46. `web/tl_im_dock.js` (new), `web/tl_im_side.js`, `web/index.html`. The owner found the phone design not right and asked for a layout proposal in line with the glass side menu; he approved an interactive preview (phone and wide, `design/phone-layout/` in the source repo) and a staged plan: (1) the phone dock and one way in to search, ask and tools, (2) a compact page header and one row of view chips, (3) the other systems. This is stage 1, a layer over the phone shell (`tl_mglass.js`) that changes no logic there. The dock is navy glass with the open section on a white tab that slides; the older glass bubble (`#tlp-bub`) floated over the item and blurred it, so it is hidden while the layer runs. The floating buttons and the top-bar actions that do not fit a phone are hidden, and a lens button in the top bar opens a sheet with search and a tile for each; a tile presses the platform's own control. Nothing is hidden unless the layer is running (`<html class="imd">`). On a phone held sideways the glass side panel did not fit in about 400px of height: it now stands down there and the dock stands on the edge under the top bar; with the phone shell on, the page no longer reserves the side menu's width or the floating-button lane. Not carried over from the preview in this stage: the compact header, the chips row and the system switcher sheet. Checked on the local build (`design/phone-layout/tests/dock.py`): 390×800, 932×430, 820×1100, the sheet (search opens the palette, «اسأل البيانات» opens the assistant, Escape closes), English, 1440×900 (layer off, buttons back), the design switched off (`?nomotion`), side-menu, page-motion and sign-in regressions, platform test 138 + 66 steps. Not yet seen on a real phone; payroll and monitoring have no phone shell and keep the floating buttons.

## CR-2026-346 · Phone held sideways: the weekly news is readable and the camera cut-out is cleared; the sign-in card no longer blinks on a slow load (202612112344)
- Minor · FR-UX-31, FR-UX-42, FR-UX-46. `web/tl_im_shell.css`, `web/tl_im_side.js`, `web/tl_im_motion.js`, `web/index.html`. (1) The owner turned his phone sideways on the home page and sent a screenshot: the weekly news was a sliver with one word per line and the home actions sat on top of it. A phone held sideways is just over 900px wide, so it gets the desktop home grid, whose actions column was `auto`: it took its full width and left the news about 120px. Reproduced on the local build at 937×431; the column is now `fit-content(55%)` and its buttons wrap (news about 375px there; 1440×900 unchanged). (2) In the same screenshot the tools button sat under the camera cut-out: the page is drawn edge to edge (`viewport-fit=cover`), so the floating buttons, the glass side panel and the page margin now add the safe-area inset (0 on every other device). (3) Found after CR-2026-345 went live: on a slow load the sign-in card's content was visible, then hidden and brought in again when loading ended, because the card's entrance in `tl_im_motion.js` now ran on a card already on screen. A frame callback in `<head>` sets `window.TL_SEEN` once the browser has drawn the half-loaded page, and the entrance is skipped then. Checked on the local build: home at 937×431, 901×600, 1180×760 and 1440×900, the card's opacity through a held-back load (stays 1), sign-in, side-menu and page-motion regressions, platform test 138 + 66 steps. The safe-area insets cannot be emulated here (they are 0 in the test browser), so the cut-out part is not verified; nothing yet seen on a real phone.

## CR-2026-345 · Phone: the sign-in screen is the new design from the first paint; the opening disc and the count behave on a busy phone (202612112304)
- Minor · FR-UX-42, FR-UX-47. `web/index.html` (design flag and sign-in styles in `<head>`, `tl-ty` on the sign-in section), `web/tl_im_type.css` (new: the styles `web/tl_im_type.js` used to write into the page at the end of loading), `web/tl_im_type.js`, `web/tl_im_page.js`. The owner opened the platform on his phone: the old sign-in screen showed first and then the new one, and the page motion looked wrong. Causes, reproduced on the local build: (1) the Motion styles and the script that sets `data-im` sat at the very end of a 6 MB page, so while it loaded the browser painted the sign-in section in the older designs (first the pre-Motion card, then the Motion hero, then the letters); the flag is now set by a small inline script in `<head>` with the same rule as `tl_im_motion.js`, the tokens, `tl_im_auth.css` and the letters styles load there too (the copies at the end stay, so the cascade for the rest is unchanged), and the name's place is kept until it is drawn so the card does not jump. (2) The opening disc was a `clip-path` animation, which is redrawn on the main thread: with the processor slowed 4× it went from fully closed to gone in one step; it is now one round layer moved and scaled by the compositor. Small screens and touch devices no longer animate blur. (3) The count could show a negative figure for one frame (seen: -1,560 for 68,240) because the first frame's clock can sit just before the start; clamped. Checked on the local build: sign-in with the font stylesheet held back at 390×800 (first paint is the navy screen with the glass card), sign-in and biometric regressions, the design switched off (`tl_im=0`: the current sign-in screen, no class left), page-motion test, phone frames with the processor slowed 4× (the disc is seen leaving, no negative figure), platform test 138 + 66 steps. Not yet seen on a real phone. The owner's wider remark that the phone design is not right is being handled as a layout proposal (interactive preview delivered, no app change yet).

## CR-2026-344 · Platform key rotation from the admin screen (202612111942)
- Architectural (encryption and keys) · ADR-0024 (new), FR-ADM-15 (new), RISK-10, runbook §5. `build/remote_admin.js`: card «تدوير مفاتيح المنصات» with last and next-due dates and one button per platform. The new key is saved first in `ops.pending`; the platform's side files (story scene layers; `simpr/`, `simpr20/`, `simpx/`, `simpp/` for Facilitation) are re-encrypted in one commit and read back; then the vault gets the platform box, goal and notices under the new key, the key in `pk`, new bundles with `rev` raised for users who keep the platform and for admins, `ops.rot` and `ops.retired`. A stopped rotation continues with the same key («كمّل التدوير»). «رجوع» to an older version re-encrypts it with the current key. The lookup's blind-index HMAC key stays stable as `_ik` inside the encrypted Facilitation box (`TL_IDXKEY` in `web/tl_seal.js`; `web/simp_portal.js`, `web/simp_lookup.js`, the update centre's lookup worker; `build/unlock.js` keeps it out of the data list). Story scenes fingerprinted with the old key need narration again; the tool counts them. Owner's approval 11 Dec 2026. Checked locally with a mocked GitHub: after rotating Facilitation every side file opens only with the new key, a Transactions story file is untouched, a two-layer scene keeps its other layer, the Facilitation notice opens with the new key, the vault is signed, both users' `rev` rise, a user signing in gets the new key and the old index key, a second rotation keeps the same index key, and a failed commit followed by «كمّل التدوير» finishes with the same key. Platform test 138 + 66 steps passed locally and in the release workflow. Renumbered from 343, which the page-motion release took.

## CR-2026-343 · Pages arrive with motion: blocks in order between views, a disc and the title word by word when a system opens; air beside the glass menu (202612111930)
- Major · FR-UX-47 (new), FR-UX-45, FR-UX-46, FR-UX-37, ADR-0009. `web/tl_im_page.js` (new), `web/tl_im_side.js` (`--ims-gap`), `web/tsrf_motion.js`, `web/index.html`. The owner asked for a more professional way for pages to appear, gave a reference video and chose from an interactive preview of five options (`design/page-motion/` in the source repo): the calm entrance for every move between views, the reference entrance once per opening of a system. The layer draws through `TL_IM` and never presses, delays or blocks a click; the single pane fade of CR-2026-339 stands down while it is on, and the side menu is still never animated on a move. Not carried over from the preview: the old page fading out first (it would mean holding the platform's own tab switch). Same change, at the owner's remark that the new menu sat against the page: 20px of air between the page's text and the panel in Arabic, English and the capsule (in Arabic the scroll bar stays beside the panel). Also fixed: under Motion the older Transactions layer threw «Cannot read properties of null (reading 'finished')» at every line chart (CR-2026-339 made its helper return nothing there). Checked on the local build (`design/page-motion/tests/page.py`): opening Transactions by a press at 1440×900 and 390×800, moves between views, an immediate return (still), system switch, leaving for home under the disc, every view of Transactions (15) and Facilitation (20) with nothing of the layer left behind, the gap at 1440, capsule, English and 950px, reduced motion (nothing runs); side-menu and sign-in regressions pass; the page errors left on the local fixture are the same three on the published source. Not yet seen on the live platform with real data, and not on a real phone.

## CR-2026-342 · Signed vault and protection against rollback (202612111923)
- Architectural (encryption and keys, top-level `vault.json` schema) · ADR-0023 (new), FR-AUTH-17 (new), RISK-33 (new). `web/tl_seal.js`: vault signing key (ECDSA P-256), `TL_VAULT_SIGNV` at the end of `TL_VAULT_SEAL` (every vault PUT), `TL_VAULT_TRUST`, `TL_VAULT_CHECKPUB`. `build/unlock.js`: the vault is verified at sign-in with the key from the user's bundle; afterwards at download and on live refresh with the key the device remembers (`tl_vpk`, `tl_vseq`); a tampered or older vault is not cached or applied, and the last good copy is used. `build/remote_admin.js`: new admin box `ops` with the key; `vp` in every bundle, `vs` in publishers' bundles, marker `vk`; the users screen shows a pending security update until every bundle has the key. `web/tl_update_center.js`: verifies before writing. `web/shell.js`: a clear message when a vault is refused. New top-level keys `ops`, `seq`, `sig` (data-model, `VAULT_KEYS`). Owner's approval 11 Dec 2026. Checked locally with a mocked GitHub: one user publish gives every bundle `vk` and the vault `seq 1` + `sig`; a later publish gives `seq 2`; a changed `logUrl` is refused (device keeps the last good copy; a new device refuses to sign in with the message); a publisher refuses to write over it unless confirmed; an older signed vault is refused on a device that saw a newer one; an unsigned vault is still accepted on a new device (transition). Platform test 138 + 66 steps passed locally and in the release workflow. **Owner action:** publish users once (Admin → users → «نشر التغييرات»).

## CR-2026-341 · Platform test in the release workflow before signing (202612111907)
- Architectural (build and deployment) · RISK-06, ADR-0020 (amendment). `tools/ci_test.sh` (new) builds a test copy of the app with two test users on dummy data and serves it on 127.0.0.1 with its `lib/` folder; `tools/ci_regress.py` (new) walks every platform and side-menu item in Chromium (admin user in Intelligence in Motion with hidden items, second user in the temporary `current` design). Any page error, CSP block or token left in `localStorage` stops the release before signing. `.github/workflows/release.yml`: new step after the syntax check (Playwright 1.63.0 from PyPI, Chromium), reports kept 14 days with `actions/upload-artifact` pinned by commit. Owner's approval 11 Dec 2026 («اعملهم انا موافق»). Checked locally: 138 + 66 steps pass; a planted page error made it fail (exit 1). Release 202612111907 went through the new step and was published by the workflow. Version bump only in the app; no behaviour change.

## CR-2026-340 · Glass side menu: a list of views under every section, a white tab joined to a rail of quick actions, capsule with a fly-out (202612111843)
- Major · FR-UX-46 (new), FR-UX-28, FR-UX-37, FR-UX-32, FR-UX-26. `web/tl_im_side.js` (new), `web/tl_im_nav.js` (`TL_IM_NAV.tree()`, the sections can live in the panel's list), `web/index.html`. The owner found the side menu poor (no sub-menus, no motion, the browser's tooltip over the labels) and approved an interactive preview (`design/side-menu/` in the source repo). The menu reserves 320px instead of 248px on wide screens. Not carried over from the preview: the account row (the account menu is in the top bar) and rail actions with no function behind them. Every entry presses the platform's own tab, so permissions, links and stories are unchanged; phones keep the bottom bar. Checked on the local build at 1440×900 (`design/side-menu/tests/side.py`): sub-lists, moves, fold, system switch, capsule and fly-out, English, narrow screen. Not yet seen on the live platform with real data.

## CR-2026-339 · Motion: the side menu and the page no longer seem to close and reopen on every move (202612111830)
- Minor · FR-UX-45 (new), FR-UX-43, ADR-0009. The owner saw Transactions and Facilitation "open and close" on every side-menu click, on desktop Chrome, the Claude browser pane and the phone. Cause, measured in the owner's own session: the v2 shell rebuilds the side menu on every click, and `web/tl_im_nav.js` put its six section buttons back still carrying `im-in`, so their entrance (`im-rise`) replayed and they dropped out of sight for about 250 ms; on top of that, the older motion layers (`web/tl_motion.js`, `web/tsrf_motion.js`) still ran under Motion and replayed card, row, bar and chart entrances on each page. Fix: buttons put back without a fresh platform drop `im-in` first and lose it when their entrance ends; both older layers stay still when `data-im="1"` (they still run for the temporary fallback design); the tab-switch fade (`im-pane` in `web/tl_im_shell.css`) starts from half-visible instead of blank. Checked locally: across side clicks the six side items stay visible the whole time and each click plays one pane fade plus the menu indicator (before: about 60 animations, side items hidden and re-entering); opening a platform plays its entrance once; Motion regression 139 steps and default regression 30 steps with no page errors and no CSP blocks.

## CR-2026-338 · Biometric sign-in offered plainly and asked for by the sign-in screen (202612111806)
- Architectural · FR-AUTH-16 (new), ADR-0022 (new), RISK-32 (new), FR-AUTH-05. `build/unlock.js`, `web/tl_v2.js` (account-menu entry), `web/tl_im_type.js` (button on the sign-in screen), `web/tl_en5.js`. The feature existed undocumented behind «تذكرني» and a button the current interface hides. Now: one question after a password sign-in on a device with a user-verifying authenticator (with or without «تذكرني», postponed 30 days by «مش دلوقتي»), an account-menu entry that turns it on (password asked and checked) or off, and a sign-in screen that asks for the biometric by itself and stays quiet when refused. Storage is the remember-me record unchanged; the typed password stays in memory three minutes at most for the question. Sign-out still removes the record. Checked on the local build with a Chrome virtual authenticator (`design/biometric/tests/bio_flow.py` in the source repo, flows A to E); not yet tried on a real phone or laptop. Release 202612111806 also carried CR-2026-337 of the English track, whose own push had an older version number.

## CR-2026-337 · The rest of the platform in English (17 texts); zoom buttons step aside on the heat map (202612111806)
- Minor · FR-UX-44 (new), FR-GEO-38 (new). `web/tl_en.js`: 17 entries and one rule for texts still Arabic in English, found by a page-by-page sweep of home, Transactions (17 pages), Facilitation (20 sections) and Monitoring on the local build: three labels read by assistive technology (system switcher, notifications bell, system tools), one sentence of the week's story, two words of the analytical reading, three lines of Facilitation, and the ask panel's greeting and seven suggestions on Facilitation. `web/tl_imap.js`: while the heat map is on, the zoom buttons (which have no effect there and covered cells on a phone) are not shown. No change to data, calculations, keys or the build. **How it reached the portal:** the first push of this change carried a version stamp (202612111757) older than the published 202612111805, which had been stamped ahead of the clock, so the release workflow stopped at its version check and published nothing; the next release on `main` (CR-2026-338, 202612111806, built by CI from taxlens-src b2fc191) merged this source and carried it. `verify_build.sh` IDENTICAL on that commit; signature valid against the portal's CI key. Tested locally on synthetic data before and after the merge: the saved sweep leaves nothing but the language switch and the synthetic names (a run in Arabic over the same pages finds 1,344 strings); the heat-map test passes at 1440 and 390 wide; earlier map and admin-screen English tests pass. Not seen in English: Payroll and Property tax (not open to the test users), three Monitoring views with no local content, anything behind a filter or a dialog; the ask panel's answers stay Arabic. No screen reader was run.

## CR-2026-336 · Retired designs «أبيض نضيف» and «الاحترافي» removed from the app (202612111805)
- Minor · ADR-0009. `tl_clean.js`, `tl_clean2.js`, `tl_pro.js` deleted (about 110 KB that loaded for everyone and applied to no one); the no-dark-mode rule moved to `web/tl_theme.js`. Checked that no other file needs their globals (`TL_PRO` calls are guarded).

## CR-2026-335 · Intelligence in Motion is the design for everyone (202612111805)
- Major (owner's decision 11 Dec 2026) · FR-UX-43 (new), ADR-0009. `web/tl_im_motion.js` (on for every user and on the sign-in screen), `web/tl_lens.js` (no longer assigned), `build/unlock.js` (per-user `legacy` retired), `build/remote_admin.js` (the design choice is Motion or the temporary fallback «الحالي», per user and per group). Tested on a local build: a normal user gets Motion, a fallback user gets the current design, the 67 pages open without page errors. Fallback and Lens code to be removed on 25 Dec 2026.

## CR-2026-334 · Chats: automatic notices fold across days (202612111746)
- Minor · FR-CHAT-02. `web/tl_chat.js`: a run of three or more automatic notices is one line even when it crosses midnight; the line names the first and last day, and the day separators inside it show only when it is opened. Checked on the chat mock (6 notices over 3 days: one line; opened: 3 days, 6 notices).

## CR-2026-333 · Intelligence in Motion sign-in «الحروف بس»: the product name drawn large (202612111746)
- Minor · FR-UX-42 (new), FR-UX-17. `web/tl_im_type.js` (new), `web/index.html`. The owner chose it from a preview of seven ideas (`design/login-type/` in the source repo). Visual layer for `<html data-im="1">` only: the name is drawn letter by letter over a red rule, the rule runs while the password is checked, a wrong password shakes the name and the card, a correct one zooms into T and leaves. No change to fields, ids, sign-in logic, keys or the Content-Security-Policy; no new external host. The current design and Lens keep their sign-in screens. Checked on the local build at 1440×900 and 390×800: draw, wrong password, right password, English, reduced motion, current design untouched.

## CR-2026-332 · Chat password path removed; admins seal notices of every platform (202612111745)
- Architectural (owner approval 11 Dec 2026) · ADR-0021, RISK-22, RISK-26, RISK-21. Users re-published: 7 of 7 bundles carry a chat secret and a chat profile, bundles are 2 KB, 54 of 60 notices sealed and `upd` sealed. Live check: the owner's chat signed in with the secret (request held `cs,u`, no password). `provision` version 7 answers 410 to a password and 401 to a wrong secret. The admin now seals notices with the key of any platform it can derive, so the last plain ones (property tax report dates) are sealed at the next publish.

## CR-2026-331 · SheetJS 0.20.3 (202612111725)
- Minor · RISK-31. `web/vendor/xlsx.full.min.js` from cdn.sheetjs.com (the npm registry stops at 0.18.5), identical to the official tarball. Read/write checked in the app and in a worker.

## CR-2026-330 · Video-room links accept https only; the portal refuses to run inside another site's frame (202612111725)
- Minor · RISK-28, RISK-29, FR-PORT-06 (new). `web/mon_video.js`; portal `index.html`.

## CR-2026-329 · Story scene fingerprints keyed with a platform key (202612111725)
- Major · RISK-23, FR-STORY-14 (new). `web/tl_story.js` (`TL_STORY_HASH(text, key)`, `TL_STORY_HMATCH`), `build/remote_admin.js`, `web/tl_studio.js`, `web/tl_hellomgr.js`. Recorded audio is recognised by the old or the new fingerprint, so the next voice run only rewrites fingerprints and records nothing again.

## CR-2026-328 · User bundles padded to the same size bands (202612111725)
- Minor · RISK-25. `build/remote_admin.js`: field `pd` makes each bundle at least 2 KB and a multiple of 1 KB. Takes effect at the next user publish.

## CR-2026-327 · No session secrets in browser storage: chat token in memory, update-reload copy encrypted (202612111725)
- Major · RISK-24, FR-AUTH-15 (new). `web/tl_chat.js` (old `tlchat_rt_*` removed), `web/tl_version.js` (one-time non-extractable key in IndexedDB `tl_resume`). Tested: the stored copy holds only iv and ct, the user is signed back in, and both copies are gone after the reload.

## CR-2026-326 · Chat signs in with a chat secret, never the password (ADR-0021) (202612111725)
- Architectural (owner approval 11 Dec 2026) · RISK-22, RISK-26, FR-AUTH-14 (new), ADR-0021. `build/remote_admin.js` (chat secret `cs` in each bundle, chat profile `cx` encrypted with the box key), `build/unlock.js`, `web/tl_chat.js`, `backend/supabase/provision.ts` (deployed as version 6; wrong or malformed secrets refused, tested). The password path stays until the users are re-published, then it is switched off.

## CR-2026-325 · Notice texts and update metadata encrypted in vault.json (202612111725)
- Architectural (owner approval 11 Dec 2026) · RISK-21, RISK-27, FR-AUTH-13 (new). New `web/tl_seal.js`; `build/unlock.js`, `build/remote_admin.js`, `web/tl_update_center.js`. Tested on a local build: sealed notices carry no figures, open with the platform key after sign-in, and show in the bell; general notices stay readable. Copies published since 22 Nov remain in Git history. Security test report: 11 Dec 2026.

## CR-2026-324 · Interactive map: the wall mode is removed; an old link that names it opens the columns shape (202612111648)
- Minor (owner's decision 11 Dec 2026) · FR-GEO-37 (new). `web/tl_imap.js` only: the interactive map's wall mode (a full-screen turn between shapes every 12 seconds with a data re-read every 5 minutes) had no button and no entry in the shape lists; the owner chose to remove it. Removed: its two functions and timers, its name, help and menu texts, the ask-box word, and its branches in sizing, the full view, Escape, the engine's keep rule and the redraw rate. A link `#imap=<platform>|wall` could still set the mode and left the map in a half state; it now opens the columns shape. The operations room's wall-screen behaviour (`web/tl_leadmap.js`, FR-GEO-34) is not touched. No change to data, calculations, keys or the build. Released through the release workflow (ADR-0020): built and signed by CI, signature valid against the portal's CI key. Tested locally on synthetic data: the old link lands in the same state as a columns link (the same test fails on the build before the removal), no list offers the mode, the presentation starts and Escape ends it, the story starts; earlier map tests pass. Not tested: the property-tax platform's map, a real device.

## CR-2026-323 · Chat messages are kept for one year
- Major (owner's decision 11 Dec 2026) · RISK-12 resolved, NFR-PRIV-02. Supabase function `tl_chat_purge` (service role only) runs daily at 03:17 UTC as `tlchat_retention`: deletes messages older than 365 days, keeps any message that carries a task not yet closed, and clears replies that point to a deleted message. It replaces an undocumented 90-day job that would have deleted open tasks and stopped at the first reply to an old message. Dry run in a rolled-back transaction: 96 of 103 messages would go at age zero, 7 kept for open tasks; nothing deleted. Migration `backend/supabase/migrations/20261211_chat_retention_one_year.sql` in taxlens-src.

## CR-2026-322 · Users re-published under the stronger password protection; 2FA on the owner's accounts (operations, docs only)
- Data-only · RISK-09, RISK-03, RISK-02, RISK-20. Owner signed in and the admin screen published users: `vault.json` now has 7 of 7 bundles at 600,000 iterations, pay key only in the super-admin bundle; open sessions asked to sign in again. Two-step verification turned on for the owner's GitHub account (Google already had it; ElevenLabs and Supabase sign in through Google and GitHub).

## CR-2026-321 · Releases are built, signed and published automatically on GitHub; the portal accepts the owner's key and the release key (ADR-0020)
- Architectural (owner approval 11 Dec 2026) · ADR-0020, FR-PORT-05 (new), FR-PORT-04, NFR-SEC-06, RISK-20 (new), RISK-02. Workflow `.github/workflows/release.yml` in `taxlens-src`; one-time setup `3-setup-auto-sign.cmd` on the owner's computer (new key and deploy key go straight into GitHub as encrypted secrets of the `release` environment, main only); portal `PUBKEYS` list. Signatures checked against a published release with the old and new verifier: valid accepted, altered app and broken signature rejected. Runbook §2 and §5a, CLAUDE.md release rule rewritten.

## CR-2026-320 · Facilitation index files encrypted with the platform key; two review decisions recorded (202612111625)
- Architectural (owner approval 11 Dec 2026) · FR-AUTH-12 (new), RISK-11 resolved, RISK-12, ADR-0018 deferred. New `web/tl_idx.js`; `simp_reports.js`, `simp_lookup.js` and `tl_update_center.js` read both forms and seal `simpr/index.json`, `simpr20/index.json` and `simpx/meta.json` on the next publish of each. Tested on a local build with the plain and the encrypted files: same list of 12 reports and same overlay, no errors; the 67-page regression shows no page errors and no blocked requests. Supabase leaked-password protection does not apply (chat passwords are derived on the server). ADR-0018 deferred by the architect: the signed app already stops a stolen data token from reaching users.

## CR-2026-319 · Interactive map in English: captions, labels on the map and the canvas shapes; heat map clear of the controls in the full view (202612111608)
- Minor · FR-GEO-36 (new), FR-GEO-35 (renumbered). `web/tl_en.js`: 41 entries for the map's explanatory and key lines. `web/tl_imap.js`: two rules for the English layer (a caption made of known parts joined by « · »; a label made of a governorate name with a rank, a figure, a percentage or an arc count, and the simulator's sentence that lists names), each answering only when every part has an English entry; the canvas passes its text through the English layer when the app is in English (circles shape, heat map, and every shape without WebGL), nothing changes in Arabic; in the full view the heat map's grid, dates and names keep clear of the top bar, the tools rail, the bottom bar and (from 700px wide) the zoom buttons, in both languages, and the name size follows the row height. No change to data, calculations, keys or the build. Tested locally on synthetic data: a sweep of the full view in English over the fourteen shapes leaves no Arabic text; a pixel check finds nothing drawn under the controls on the heat map (39,417 px under the top bar before); in a browser without WebGL the fourteen shapes and the presentation draw on the canvas without errors; earlier map tests pass. Not tested: the property-tax platform's maps in English, a real phone, a real device without WebGL. Requirement ID: FR-GEO-33 was recorded twice (CR-2026-305 and CR-2026-306); the CR-2026-306 requirement is now FR-GEO-35.

## CR-2026-318 · Chats: easier to use (counts people's messages only, cleaner conversation and list, visible controls, panel beside the page) (202612111603)
- Major · FR-CHAT-01, FR-CHAT-02 (new), FR-UX-34/36 unchanged. Owner, 11 Dec 2026: the chat feels hard to use; review it, then apply all seven findings. Read on the owner's signed-in session before the change: of 103 loaded messages 72 were automatic notices and the button showed 27 with one unread message from a person; a conversation had 182px of fixed bars above the messages. `web/tl_chat.js` only, interface and counting; no change to the chat backend, its tables, encryption, keys or what is sent. (1) Unread counts take people's messages only (kind other than `system`) and skip platform channels whose key is not in the user's bundle; three or more automatic notices in a row on one day fold into one line; the list preview and order follow the last message from a person. (2) A conversation shows its header only; the back button carries the count of news elsewhere; Esc goes back, then closes. (3) The list folds empty direct chats, chats with an unavailable user and channels without a key under one line; «رسالة جديدة» is a button with its own screen; weekly summary and alert sound moved into a labelled menu; three tabs. (4) Every message has a visible ⋯ button beside its bubble (it was hover-only and absent on touch). (5) Controls are 44px on touch screens and request buttons taller. (6) From 1600px wide the panel stands beside the page and the top bar (body padding and the bar's left edge; a resize event lets charts refit); narrower screens keep the overlay because the platform pages have no room. (7) Short composer hint, labelled ready replies, larger text on phones. Verified on the local synthetic build against a mock of the chat backend (`design/chat/tests/chat_mock.py`, invented people and messages, fake keys, nothing leaves the machine) at 1440×900 and 390×800: counts, folds, header-only conversation (60px against 182px), sending, message menu, Esc, new-message screen, tap sizes, and the panel beside the page at 1920 and not at 1440; no page errors. Not verified before release: the real backend and a real phone.

## CR-2026-317 · App signing switched on: the portal holds the owner's public key; release 202612111600 signed
- Architectural (owner approval 10 Dec 2026) · ADR-0017, FR-PORT-04, NFR-SEC-06, RISK-05 resolved. Key created on the owner's computer; `app.html.sig` and `app-v2.html.sig` verified against the published files before the portal key was set. From now on every release is signed before `version.json` (CLAUDE.md rule 4).

## CR-2026-316 · Supabase: the provision function reads each bundle's iteration count; RLS helper functions no longer callable by anon
- Architectural (owner approval 10 Dec 2026) · RISK-12, FR-AUTH-09. `backend/supabase/provision.ts` (now kept in the source repository) used a fixed 200,000 iterations, so chat and monitoring sign-in would have failed after users are re-published at 600,000. Migration `security_definer_helpers_not_for_anon`. Checked: provision answers, a signed-in member still reads channels, messages and monitoring items.

## CR-2026-315 · ADR-0018 proposed: move the app to its own repository so the admin publishing token can touch data only (docs only)
- Architectural, proposed · RISK-02 · `docs/adr/0018-separate-app-repository.md`. Waits for the owner to create the repository.

## CR-2026-314 · Signed app releases: signing tool, portal check and release rule (ADR-0017) (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-PORT-04, NFR-SEC-06, RISK-05, RISK-02. `tools/sign_app.js` in the source repository (ECDSA P-256, key created and kept on the owner's computer); the portal runs only an app whose signature verifies once its public key is set, re-checks the cached copy and otherwise keeps the last verified copy. Release rule in CLAUDE.md and runbook §5a. Tested locally: valid signature runs, a changed byte is refused and the cached verified copy keeps running, no cached copy shows the load error, no key behaves as before.

## CR-2026-313 · The payroll key is written only into the super-admin's bundle, marked by a bundle flag (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-AUTH-10, RISK-03. `remote_admin.js`, `build_single.js`, `unlock.js`. Admins can still derive every key from the admin key box by design.

## CR-2026-312 · Password keys use 600,000 PBKDF2 iterations; older bundles still open and are re-wrapped at the next user publish; 12-character minimum for new passwords (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-AUTH-09, NFR-SEC-03, RISK-09. The iteration count is stored per bundle (`it`). Sign-in measured at about 0.3 s on a desktop. Publish users only after this version has reached every device (older versions cannot open the new bundles).

## CR-2026-311 · Content Security Policy for the app, logging blocked requests; OCR (tesseract.js) served from lib/ with verified worker and core (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-AUTH-11, NFR-SEC-11, ADR-0019, RISK-07, RISK-19. A request to an unlisted host is refused and logged once as `csp_block`. Verified with a local build: the 67 platform pages and the admin screen behave as the published app with no blocked request; OCR reads a test image.

## CR-2026-310 · Every outside library loads from the platform's lib/ folder with SRI; workers built from verified text (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-AUTH-08, NFR-SEC-10, RISK-07. SheetJS, JSZip for workers, pdf.js and its worker, qrcodejs, Leaflet and its CSS, markercluster, GoogleMutant at the same versions from npm. Also fixes a race in the jurisdiction map when the Google key fails before the Google layer is ready.

## CR-2026-309 · Publishing token, ElevenLabs key and log key are no longer saved in the browser; they stay in the encrypted bundle and in memory (202612111600)
- Architectural (owner approval 10 Dec 2026) · FR-AUTH-07, NFR-SEC-09, RISK-18. Old copies are removed at sign-in; an admin keeps them for that session only and publishes users once to store a missing key in the bundle.

## CR-2026-308 · Operations room: Facilitation gets its weekly series (202612111534)
- Minor · FR-GEO-10, FR-GEO-33. Found on the owner's signed-in session while checking CR-2026-305 on the real figures: only Transactions had a weekly series, so the status wall showed Facilitation as a bare total and the trend scene drew a single line. `web/tl_leadmap.js`: when the map figures of Facilitation carry no history, its 12 weekly values come from its daily requests (each week is 7 days ending on the last day of data), so its status row, wall card and trend line show last week against its own average like Transactions. Payroll stays a total: its headline figure is a level read at uneven dates, not a weekly flow. Aggregated figures already in the page; no change to keys, vault, build or external services. Verified on the local synthetic build (two lines in the trend scene, no panel on the map, no page errors) and, before the change, read on the real session: 12 full weeks of daily requests are present. Real-session checks of CR-2026-305 at 1600×900: no panel or title on the map, the three status rows, the camera moved in on the top three governorates, the four scenes opened with nothing clipped, no errors.

## CR-2026-307 · Operations room on a wall screen: exit button, back by itself after an update, whole window without full screen (202612111518)
- Minor · FR-GEO-34. Follow-up to CR-2026-305 (its known limit: after an app update the room had to be opened again; and the room had no exit a touch screen can reach). `web/tl_leadmap.js`: a ✕ exit button in the room's top bar (it fades with the pointer after 3 s and returns on movement or touch); when real full screen is refused or lost the room covers the whole window instead of sitting under the app bar; the room reopens by itself after the app reloads itself with the room open (a time mark in sessionStorage, valid 4 minutes, set at the moment of the reload), with one quiet rebuild of its figures 20 s after opening. `web/tl_version.js`: with the room open, a new published version is applied through the existing 30-second countdown without anyone pressing the button, at most once every 10 minutes for the same version, and the reload leaves the mark for the room. The session resume itself is the existing mechanism, unchanged; no change to keys, vault, build or external services. Verified on the local synthetic build: the room back with its figures 9 s after the app's own reload; with a newer version answered for version.json the countdown bar appeared and the room was back 50 s later; exit by the button; a reload with the room closed does not open it; no panel on the map and the four scenes at 1600×900, 1024×720 and 390×800 without full screen; no page errors. Not verified: a real wall screen, a real published update with the room open. Left as is: the admin's weekly-video reminder still shows over the room (NTF-2 lets messages with an action through).

## CR-2026-306 · Interactive map: the presentation on a phone; English hover lines (202612111505)
- Minor · FR-GEO-35 (first recorded as FR-GEO-33, an ID CR-2026-305 already held; renumbered in CR-2026-319). During the presentation on a phone the key and its line sat 242 px above the bottom edge, in the place kept for the rail and the time bar that the presentation hides; they now sit at the bottom edge and the map takes the height. English entries for the hover lines of the foreigners and arcs shapes. web/tl_imap.js and web/tl_en.js; no calculation or data changed. Verified on a local build at 1440x900 and 390x844 (gim19 extended) with reruns of gim17, gim21, gim12 and gim20. A real phone was not exercised.

## CR-2026-305 · Operations room: scenes, spotlight on the top three governorates, target progress, wall mode, refresh by itself, milestones (202612110522)
- Major · FR-GEO-10, FR-GEO-33 (new), FR-GEO-34 (new). Owner, 11 Dec 2026: build six of the seven proposals for the room (all but the prioritised alerts panel) and publish. `web/tl_leadmap.js` only. (1) The room rotates between four scenes, with a button for each in the top bar: the map (each system 12 s), a status wall, the last 12 weeks of each system against its own average, and the top five governorates per system. (2) In the map scene the camera moves in on the three governorates with the highest count and returns; with the map engine its own camera moves, without it the drawing is scaled. (3) A progress bar on the weekly target of Transactions (the existing `progress` calculation) or on a system's goal, shown only when one is set. (4) Wall mode: Screen Wake Lock while the room is open, pointer hidden after 3 s, panels drawn larger from 2200px and from 3200px wide; the top bar's height is measured and the rest is laid out under it. (5) The room rebuilds its figures within 30 s after the app's existing 2-minute data pull brings a new publish (it compares a signature of the published data in the page; no new request). (6) When a total passed a round mark in the last week of data, the title, ticker and status wall say so, with confetti at most once every 15 minutes. Also: the refused full-screen request no longer leaves an unhandled promise error; on narrow screens the governorate card is not shown. No change to keys, vault, build or external services; no new library. Verified on the local synthetic build with governorate figures injected: no panel or title on the drawn map at 3840×2160, 2560×1440, 1600×900, 1366×768, 1024×720 and 390×800, in full screen and under the app bar; the four scenes at those sizes; the rotation by itself over 76 s; the camera back at the same view after the spotlight; the fallback without the map engine; target bar, milestone and the rebuild after new figures; the normal map screen and the Studio unchanged; no page errors. Not verified: a real wall TV, the Wake Lock on a real device, a real data publish while the room is open. Known limit: after an app update reload the room has to be opened again; the admin's weekly-video reminder still shows over the room (it carries an action).

## CR-2026-304 · Interactive map: twelve of the fourteen shapes on the engine (202612110457)
- Major · FR-GEO-30, FR-GEO-31, FR-GEO-32 · ADR-0016 (same engine and pinned library; no new external service; no calculation changed). The engine takes three new options: a colour per governorate, a label per governorate, and stacked parts per column. The six colouring shapes, the actions, foreigners, arcs and offices shapes, the stacked columns and the story's group scene now use the same map as the columns, with the colours each shape computes (the colour on screen was compared with the computed one) and their own marks over the map. The enlarged Delta, which sat half behind the key in the full view, is drawn above it; signed numbers in labels read left to right. Differences from the canvas: the enlarged Delta is a picture and cannot be pressed; an office's name shows on hover and is no longer written at high zoom. Verified on a local build with synthetic data at 1440x900, at 390x844 and in the night look (gim20 to gim23) with reruns of the earlier map tests. A real device, a device without WebGL, English, a screen reader and the property-tax platform's three-part columns were not exercised. The circles shape, the heat table and the story's hexagon scene stay on the canvas: they are not geographic maps.

## CR-2026-303 · Operations room: the system title no longer sits on the south of the map (202612110433)
- Minor · FR-GEO-10. Follow-up to CR-2026-302, found on the owner's signed-in session right after it went live: with real figures the title under the map has two lines, and when the room does not get real full screen it opens under the app bar, 64px lower; the map height was computed from the screen height, so the title lay over the southern governorates. `web/tl_leadmap.js` (styles only): in the operations room the map now takes what is left of its own cell after a reserved strip for the title (and, on narrow screens, for the cards under it), so the result is the same in full screen and under the app bar. Verified on the local synthetic build with a two-line title, in full screen and with full screen refused, at 1920×1080, 1600×900, 1366×768, 1280×720, 1024×720 and 390×800: no panel and no title intersects the drawn governorates.

## CR-2026-302 · Operations room: no card on the map; Stories Studio: an exit button (202612110418)
- Minor · FR-GEO-10, FR-STORY-07. Owner, 11 Dec 2026: the cards in the operations room cover the map; the Studio screen has no exit button. Operations room, read on the owner's signed-in session at 1600×900: the map key, the systems status box and the governorate card sat on the drawn map and the caption on the ticker; the rules that cleared the side cards applied only under 1100px, and there the status box still sat on the map. `web/tl_leadmap.js` (styles, plus one line that folds the status box on a phone): above 1100px the status box and the key dock in a left column, the card of the system in turn and the governorate card in a right column, and the map is drawn larger between them; at 1100px and below the map is drawn on top with the status box and the card side by side under it; on a phone the card takes the full width, the status box starts folded and the top bar is one compact row. The page leaves room for the ticker, and the pinned card no longer resolves against a missing grid area. Studio, `web/tl_studio.js`: a «خروج» button at the start of the screen (its own row on a phone), Esc closes the Studio when nothing is being prepared or previewed, and closing no longer throws from the direction observer. No change to keys, vault, build or external services. Verified on the local synthetic build (operations room at 1920×1080, 1600×900, 1366×768, 1100×700, 1024×720 and 390×800: no panel intersects the drawn governorates and the panels do not overlap each other; Studio opens, closes by the button and by Esc at 1440 and 390 wide; Studio and cinematic checks unchanged). Not verified: the operations room on a wall screen in real full screen, a real phone.

## CR-2026-301 · Cinematic story form: Facilitation text and activity names fixed on the real data, shots joined by a morph (202612110358)
- Major · FR-STORY-13. Owner's review, 11 Dec 2026: text colliding, activity names unclear, no morph between scenes. Read on the owner's signed-in session: the real series is 92 weeks over two years with official activity names of up to 105 characters (the test fixture was 40 weeks with short names; it is now 92 weeks with the official wording). `web/tl_cx.js`: the daily pulse is a calendar with a row per year; month names are thinned and carry the year; the peak label no longer sits on the axis unit; activity names are shown in full (own line above the bar, numbered bubbles with a legend, two-line map titles and rows); stacked map labels; distinctive governorates outlined. Every shot now knows its neighbours, and seven joins morph one element into the next shot (total into the journey, journey line into the chart, chart into the calendar, calendar into the milestones, milestones into governorate columns, governorate rows into activity rows, bars into bubbles, sector clusters into the map). Text styles name fallback fonts after Cairo. No change to keys, vault, build or external services. Verified on the local synthetic build (stills of every scene and of every join, cuts with beats removed, leadership and Transactions checks, a 93.5 s MP4). Record: `taxlens-src/design/cinematic-form/RECORD.md` §9.

## CR-2026-300 · Interactive map: the presentation inside the full view (202612110345)
- Minor · FR-GEO-29. The presentation's look predates the full view, so its night stage kept the rail, the zoom buttons, the governorate list and the shape switch on top of it, and the line being presented was faint; they are hidden while it runs and the line is readable. Leaving the presentation closed the full view as well (it gave up the full screen that the full view was using); it now returns to the full view, by the way-out button and by Escape where the key reaches the page. In the browser's own full screen Escape is taken by the browser and ends both, as before. web/tl_imap.js only; no calculation or data changed. Verified on a local build at 1440x900 and 390x844 (gim19) with reruns of gim17, gim18, gim16 and gim12. The spoken tour and a real device were not exercised.

## CR-2026-299 · Interactive map: story and presentation column scenes on the engine; keyboard in the menus (202612110317)
- Major · FR-GEO-27, FR-GEO-28 · ADR-0016 (same engine and pinned library; no new external service). The column scenes of the map story and of the presentation were drawn by the old canvas, so the same figures showed on two different maps; they now use the engine, which is set aside between scenes and mounted once per visit. A mount that finishes after the engine was switched off is discarded. Rail menus and the side panel are operable from the keyboard with the focus going in and coming back; Escape closes the side panel before it leaves the full view. Verified on a local build with synthetic data (gim17, gim18 and the earlier map tests). The wall mode (no control starts it in the current screen), the spoken tour, a device without WebGL and a screen reader were not exercised. Every shape other than the columns is still drawn by the canvas.

## CR-2026-298 · Administration screen, slice 8: English throughout, the phone hint and the add-user form (202612110222)
- Minor · FR-ADM-14. A sweep of the screen in English found 46 Arabic strings, 37 of them drop-down entries; 39 dictionary entries and a rule for lists of known names joined by a comma leave 5 (three Arabic examples inside English text, two hover tips with a group code). Every list option carries its own value, so a translated label does not change what the admin code receives. On a phone the hint says a user is pressed first and the add-user form is one column. Display layer and dictionary only (web/tl_admin2.js, web/tl_en.js). Verified on local builds with throwaway accounts; the new entries apply wherever the same words appear, and the rest of the platform in English was not gone through page by page.

## CR-2026-297 · Administration screen, slice 7: the permission matrix as one grid, searchable, with sign-in names (202612110200)
- Minor · FR-ADM-13. The search box did not filter the permission matrix at all (the layer looked for tbody rows and the matrix has none; live since the first layer); it now filters by name, group and sign-in name. The matrix scrolls inside itself with the header row and the names pinned, and each name carries its sign-in name. Display layer only (web/tl_admin2.js). Verified on a local build with 33 synthetic test users at 1366x768 and 390x844, including that a tick still registers as a pending change. Publishing a tick and a real phone were not exercised.

## CR-2026-296 · Administration screen, slice 6: on a phone a user is one line that opens on a press (202612110134)
- Minor · FR-ADM-12. Measured on a local build with 33 synthetic test users: the phone users list is 3,040 px where it was 8,287 px (80 px a user closed, 223 px before). One user open at a time; a user being edited stays open. In English the three inline labels of a user read Group, Platforms and Last seen (Arabic since CR-2026-292). Display layer only (web/tl_admin2.js), phone widths only; the desktop table is unchanged. Verified at 390x844, 360x740, 1366x768 and English at 390x844. A real phone, applying an edit and publishing it were not exercised.

## CR-2026-295 · Administration screen, slice 5: story settings as sections that open one at a time (202612110105)
- Minor · FR-ADM-11. The story settings card is 663 px with everything closed where it was 6,465 px (711 px on a phone); 136 fields and 207 buttons before and after. A reading of the code showed the Story Studio does not replace these settings (it never reads or writes the platform-wide story settings), so nothing is removed and the earlier plan to replace the card with a link is dropped. Display layer only (web/tl_admin2.js). Verified on a local build with a throwaway local admin at 1366x768 and 390x844: open and close, one at a time, moving a scene and resetting the order, keyboard. Save and publish from the card, dragging a scene by hand, English and a real phone were not exercised.

## CR-2026-294 · Administration screen, slice 4: groups and new texts in English, the permission matrix on a phone (202612110047)
- Minor · FR-ADM-10. In English nearly every card sat under the last group, because card titles are translated before the display layer reads them (live since CR-2026-291); cards are now grouped by either title and keep their group. English entries for the group names, the six start actions and the story row. The permission matrix on a phone is a sideways-scrolling table with the user name pinned (card 399 px where it was 1589 px for three users). The start-page status line shows the user count without a colon. Display layer and dictionary only (web/tl_admin2.js, web/tl_en.js). Verified on a local build with a throwaway local admin: English at 1366x768, the matrix at 390x844 and 360x740. A real phone, the matrix with many users and English on a phone were not exercised.

## CR-2026-293 · Cinematic story form: the leadership story (202612110026)
- Major · FR-STORY-13 (extended). Owner's «كمل», 11 Dec 2026. `web/tl_cx.js` only. The leadership cut: opening and summary cards (`intro`, `duo`), a chapter for Transactions and one for Facilitation (the chapter card plays the platform's own opening shot, then its shots), and the closing lights with the leadership layers (`egl`, `outro`). One film per chapter with its own figures and clock; chapters of platforms without cinematic shots are not in the cut. Same scenes, texts and recordings as the classic leadership story. Transactions `trend` header drops its second line when the peak label sits under it. No change to keys, vault, build or external services. Verified on a local build with synthetic data (whole timeline with no shot in error, external edition without money text, cuts with scenes removed, an 87.5 s MP4 across both chapters; classic leadership, Transactions and Facilitation checks unchanged). Not verified: real figures and recordings, the cut watched at normal speed. Record: `taxlens-src/design/cinematic-form/RECORD.md` §9.

## CR-2026-292 · Administration screen, slice 3: users and the edit form on a phone (202612110012)
- Minor · FR-ADM-09. A user block is 223 to 247 px where it was 460 px; the edit form is one column at 16 px. Display layer only (web/tl_admin2.js), phone widths only. Verified on a local build with a throwaway local admin at 390x844, 360x740 and 1366x768. A real phone, the permission matrix on a phone and the English form were not exercised.

## CR-2026-291 · Administration screen, slice 2: a start page with direct actions and four groups by task (202612102357)
- Major · FR-ADM-08. Six tabs by code section become a start page and four groups; the 7,200 px story settings are folded behind one row, nothing removed. Also fixes a CR-2026-290 defect: on phone widths a notification toast could sit over the active publish bar. Display layer only (web/tl_admin2.js). Verified on a local build with a throwaway local admin at 1366x768 and 390x844. The English form of the new texts, publishing from the screen, the owner's own account and screen readers were not exercised.

## CR-2026-290 · Administration screen, slice 1: its name, the platform's colours, a publish bar that rests when nothing waits (202612102339)
- Minor · FR-ADM-07. First slice of the owner's request to make the screen simple and direct (audit and direction in the source record). Display layer only (web/tl_admin2.js); build/remote_admin.js untouched. Verified on a local build with a throwaway local admin at 1366x768 and 390x844. Publishing from the screen, the English form and the owner's own account were not exercised.

## CR-2026-289 · Cinematic story form: «مصر بتنوّر» keeps its full length (202612102329)
- Minor · FR-STORY-13. First reading of the Facilitation cut on the owner's signed-in session after CR-2026-288 (counts, lengths and error flags only): 23 scenes, all recorded, no shot in error, 237 s; the closing lights ran 1.67 times faster than designed because their sentence is short. The lights beat now lasts its designed length for both stories, and the week readout of the Facilitation chart stays inside the frame. `web/tl_cx.js` only. Verified on the local synthetic build (Facilitation cut over its whole timeline, no shot in error). Not verified: the pictures with real figures. Record: `taxlens-src/design/cinematic-form/RECORD.md` §9.

## CR-2026-288 · Cinematic story form: the Facilitation story, and Transactions re-seated on the measured recordings (202612102323)
- Major · FR-STORY-13 (extended). Owner's instruction, 10 Dec 2026: build Facilitation directly on the Transactions narrative and review its current story. `web/tl_cx.js` only: `SHOTS.simp` (23 of the 25 classic scenes in 11 shots; the chapter card and the montage stay out), `mkDataSimp()` (figures from the scene objects and `SIMP_MODEL()`), and the Facilitation shots. Same scenes, texts and recordings as the classic story; `news` and `speed` change place, the five activity maps become one shot, galaxy and mosaic one shot. Transactions: with the real recordings of 10 Dec the narration of `race`, `govs`, `chn` and others was far longer than its picture, so the `spread` shot is re-seated (first month to today under «قبل وبعد», the race replays under its own sentence) and a picture slows to half speed before it holds (was 0.7). No change to keys, vault, build or external services. Verified on a local build with synthetic data for both platforms (stills of every scene, cuts with beats removed, a Facilitation cut exported to MP4, Transactions with the measured lengths; Studio and classic stories unchanged). Not verified: Facilitation with real figures or against its real recordings, the cut watched at normal speed, a real phone. Record: `taxlens-src/design/cinematic-form/RECORD.md` §9.

## CR-2026-287 · «إدارة المنصة» is reachable on the Intelligence in Motion home (202612102320)
- Minor · FR-ADM-06. Owner report: the entry was missing for the owner's account. Cause: the home's hero rule hid the button's line, and the user menu listed the entry only while the button was visible. The right itself (admin key in the bundle) is unchanged. Verified on a local build with throwaway local accounts (admin: shown and opens; normal account: absent). The owner's own account on the platform was not exercised.

## CR-2026-286 · Menus and panels of the interactive map close reliably, stop crowding the map and move safely (202612102256)
- Minor · FR-GEO-26. Owner report: menus cover the map and cannot be moved or closed. Audit before the change: the close button of every rail menu lay under the drag handle; no close on Escape or outside press; the drawer had no close control and opened with the card; 78% of the stage covered on a phone. Verified on a local build with synthetic data at 1366x768 and 390x844. A real phone, native full-screen Escape and screen readers were not exercised.

## CR-2026-285 · Spoken numbers in the narration follow the screen (202612102247)
- Minor · FR-STORY-03 (reworded). Owner's report on the «العمدة» narration and his choice between two voice samples, 10 Dec 2026. `SAY()` now speaks a figure at the precision the screen shows instead of the nearest whole unit (1.84 billion was spoken as «حوالي اتنين مليار»), says «حوالي» once per sentence and only when a figure was rounded, uses the short form of three to ten before a counted noun, adds diacritics to number words a voice can misread and drops the tatweel after an attached preposition. Consequence: every Arabic scene whose spoken text has a number has a new narration hash and stays silent until it is recorded again in the admin recorder (voice credits); English and French recordings are untouched. Verified on a local build with synthetic data (spoken texts of the Transactions story, classic and cinematic stories play). The new recordings can only be judged by the owner.

## CR-2026-284 · Cinematic story form: the picture follows the narration (202612102238)
- Minor · FR-STORY-13. Owner's report after the first run with the real recordings: sound and picture apart in some scenes. A scene with a recording now lasts as long as the recording and its part of the shot is spread over that length; each recording sits on what it talks about (first month to today, the standing, the top-five line, the river's total, the closing line after «مصر بتنوّر»); the `m_rise` and `m_dots` recordings leave the cinematic cut because they repeat figures already spoken on the same shot; the forecast shot shows the two figures its recording says. The classic story is unchanged. Verified on a local build with synthetic data and a stand-in length per scene; the real recordings can only be heard on the owner's device.

## CR-2026-283 · «الشكل السينمائي»: a second form of the Transactions story in the Studio, marked trial (202612102220)
- Major · FR-STORY-13 (FR-STORY-07, 10, 12 unchanged; ADR-0013 and ADR-0014 apply as they are; RISK-15 unchanged). Owner's request and «انشر», 10 Dec 2026. The same scenes, figures and narration texts as the current story, ordered into 15 continuous shots on a tilted map (`web/tl_cx.js`); the Studio gets a «الشكل» choice; a cinematic video job takes the page snapshot on every frame. No new data, key, external script or `vault.json` key. Arabic and landscape only for now; other choices play the current form with the reason shown. Verified on a local build with synthetic data: classic story and classic export unchanged, 25 scenes in 15 shots in the player and in the Studio preview, a cut with scenes removed, the external edition without any money text, and a 67 s cinematic export read back from the file. Not exercised: real figures and the real narration recordings (owner's device), a full-length or high-quality export, a real phone or tablet. Design record in the source repository: `design/cinematic-form/RECORD.md`.

## CR-2026-282 · Docs only: the ElevenLabs entry names the narration model the app offers (Eleven v4 now, not v3) and records that model training on the account's data is off (10 Dec 2026)
- Minor (documentation) · FR-STORY-02, FR-STORY-03 · `docs/integrations/integrations.md`. No change to the app, data or `version.json`.

## CR-2026-281 · The interactive map's column mode is drawn by the map engine for every user (202612102201)
- Major · FR-GEO-25 (FR-GEO-21, 23 and 24 reworded: no longer a trial). Owner decision «افتحه للكل» on the status board, 10 Dec 2026. One device can switch it off; the earlier canvas drawing is the fallback. Verified on a local build with synthetic data at desktop and phone widths (list and keys, exports, night, forecast, comparison). A real device, a device without WebGL and alert pulses were not exercised.

## CR-2026-280 · The engine trial of the interactive map keeps the column mode in night, forecast and comparison, with eased values and the overlay marks (202612102134)
- Minor · FR-GEO-24. The trial stays off for users. Verified on a local build with synthetic data (night, forecast, playback, comparison, note mark). Alert pulses, the English form of the new key lines and a real device were not exercised.

## CR-2026-279 · The column scene of the map engine: calm tilt, exact fit, key colours equal to the map, names above columns (202612102109)
- Minor · FR-GEO-23. Used only by the interactive map's engine trial, which stays off for users. Verified on a local build with synthetic data at 1440x900, 1024x768 and 390x844. The dark theme and a real device were not exercised.

## CR-2026-278 · On a phone the interactive map shows one sheet at a time for a chosen governorate, with the governorate visible above it (202612102038)
- Minor · FR-GEO-22. Before: 7 to 9 overlapping pairs at 390 and 360 px; after: none (local build, synthetic data). A real phone and landscape were not exercised.

## CR-2026-277 · «كرموز واللبان» is placed at Karmouz; the map engine shows a selection in the next frame; a switched-off trial of the interactive map on the engine (202612102004)
- Minor · FR-GEO-20, FR-GEO-21. On the 117 office names the finder now places 90. The trial is off for every user; with it on, tests pass on a local build with software rendering, and film frame rate on a real device is not measured.

## CR-2026-276 · Transactions offices are linked to the directory by confirmed names, and five office points are added to the directory (202612101915)
- Minor · FR-GEO-20. Directory: 331 entries, 218 with a point; the five new points come from public Google Maps listings read on 10 Dec 2026, approved by the owner. On the 117 office names of the aggregate the finder places 89 (the earlier matching placed 72, five of them at another office). The leadership map was not opened in a browser before release (it needs property-tax data).

## CR-2026-275 · The interactive map has a governorate list and keyboard control (202612101657)
- Minor · FR-GEO-19. Verified on a local build with synthetic data; screen readers not exercised.

## CR-2026-274 · Unread notices after sign-in and the live-update message appear in the one notification stack (202612101611)
- Minor · FR-NOT-03 (presentation change in build/unlock.js with the owner's approval of 10 Dec; sign-in, keys and read state untouched). The live-update message was not exercised in a test: it needs published data to change during a session.

## CR-2026-273 · Charts get a reading line, a values table and a large view, with units on axes and a result sentence on the leadership chart; links per page, a pressable path and keyboard in header menus; Story Studio playback controls, high-quality files, keyboard order and English; three more messages on the one notification system; counts on the registrants-per-governorate chart no longer carry a pound sign (202612101552)
- Major · FR-AN-22, FR-AN-23, FR-UX-40, FR-UX-41, FR-STORY-12, FR-NOT-03. Verified on a local build with synthetic data; screen readers, real phones and the leadership story end to end are for the owner's trial after release.

## CR-2026-272 · Stories Studio can be given to one user from the user edit form in platform administration (per-user grant), next to the existing per-group setting (202612100715)
- Minor · FR-STORY-10, FR-STORY-11.

## CR-2026-271 · One notification system (single host, limits, priority, grouping, pausable timers, presentation rule) and navigation fixes (phone dock follows the open platform, full system name in the phone header, Escape and focus return on header menus and the bell, Back and Forward stay in the app) (202612100700)
- Major · FR-NOT-02, FR-UX-38, FR-UX-39 (touches the bell UI in build/unlock.js with the owner's approval of 10 Dec).

## CR-2026-270 · Foreigners is the fourth map view beside Governorates and offices, Interactive and Offices map; the Maps | Foreigners switch inside the interactive map is removed (202612100645)
- Minor · FR-TSRF-14.

## CR-2026-269 · Interactive maps on the approved boundaries with honest scales and legends: one scale per timeline, forecast and scenario named apart, no blended transitions, play state, reduced motion, clean full-screen exit, phone stage order; Egypt tax map usable on phones (202612100630)
- Major · ADR-0016, FR-GEO-15, FR-GEO-16, FR-GEO-17, FR-GEO-18.

## CR-2026-268 · Foreigners moves inside Interactive maps: a Maps | Foreigners switch in the full-screen top bar and above both pages, the Foreigners tab out of the menus (links and screen permissions unchanged); the interactive map redraws after a resize (202612100615)
- Minor · FR-TSRF-14.

## CR-2026-267 · Egypt in Focus step 2 (ADR-0016): the Egypt tax map and operations room draw the governorate shapes with the one map engine as a base under the existing overlay; previous shapes kept as fallback (202612100600)
- Major · ADR-0016, FR-GEO-14.

## CR-2026-266 · Owner decision: tax due and transaction value from the disposals sheet shown in pounds (the sheet is in piasters); corrected at the single read point for published data and in the aggregation for new uploads (202612100545)
- Minor · FR-TSRF-13, FR-TSRF-12.

## CR-2026-265 · Egypt in Focus step 1 refinement after the live check: legend under the map instead of over it, unit beside the legend title, readable selected label, tighter phone framing (202612100530)
- Minor · FR-GEO-13.

## CR-2026-264 · Egypt in Focus step 1 (ADR-0016): MapLibre GL JS as the one map engine, on demand with SRI and no external map service; the Transactions governorate map drawn by it from embedded administrative boundaries, SVG map kept as fallback (202612100515)
- Architectural · ADR-0016, FR-GEO-13.

## CR-2026-263 · Owner decisions: value bands counted on pounds (sheet is in piasters) with truthful labels for existing data; Facilitation brief uses the combined SAP and Excel acceptance (202612100500)
- Minor · FR-TSRF-12, FR-SIMP-11.

## CR-2026-262 · Phase II P-19 (part 3): Payroll and foreign-buyers second-axis series moved to their own panel (202612100445)
- Minor · FR-PAY-02.

## CR-2026-261 · Phase II P-12: scenario lab on the Transactions what-if simulator (saved scenarios side by side, one-at-a-time sensitivity) (202612100430)
- Minor · FR-TSRF-11.

## CR-2026-260 · Phase II P-05: registration cohort table by channel on the channels screen (published figures only) (202612100415)
- Minor · FR-TSRF-10.

## CR-2026-259 · Phase II P-19 (part 2): Facilitation second-axis series moved to their own panel; Transactions legends name the lower panel (202612100400)
- Minor · FR-SIMP-12, FR-TSRF-09.

## CR-2026-258 · Phase II P-19 (part 1): rate drawn in its own panel under the bars instead of a second axis; governorate ring replaced by sorted bars (Transactions) (202612100345)
- Minor · FR-TSRF-09.

## CR-2026-257 · Phase II P-07: leadership brief on the Facilitation leadership view (seven rule-written lines from the platform's own figures) (202612100330)
- Minor · FR-SIMP-11.

## CR-2026-256 · Phase II P-07: leadership brief on the Transactions leadership view (seven rule-written lines from the platform's own calculations) (202612100315)
- Minor · FR-TSRF-08.

## CR-2026-255 · Phase II P-10: review signals list on the Facilitation risk-indicators screen (ordered, with reason and source; prompts for human review only); slope tiles two per row on phones (202612100300)
- Minor · FR-SIMP-10, FR-AN-21, FR-TSRF-07.

## CR-2026-254 · Phase II P-18: period comparison as slope tiles above the table, and a flag when the later period is not complete (Transactions) (202612100245)
- Minor · FR-TSRF-07.

## CR-2026-253 · Phase II P-11: e-invoice adoption funnel and widest gaps on the portal-registration screen (Facilitation) (202612100230)
- Minor · FR-SIMP-09, FR-AN-21.

## CR-2026-252 · Phase II P-09: decision-time service level in Facilitation (days by which 50/80/90% are decided, cumulative curve, age of pending forms, recency caveat) (202612100215)
- Minor · FR-SIMP-08, FR-AN-21.

## CR-2026-251 · Phase II P-06: inspection backlog in days and referral reason by tax office on the reasons screen (cells under 5 cases not shown) (202612100200)
- Minor · FR-TSRF-06, FR-AN-21.

## CR-2026-250 · Phase II P-04: concentration of tax due, disposals and inspection referrals across tax offices (top 5, top 10, offices making 80%, cumulative curve) on the map and offices screen (202612100145)
- Minor · FR-TSRF-05, FR-AN-21.

## CR-2026-249 · Phase II P-03: forecast range and accuracy in Facilitation (the month-end forecast replayed on earlier months at the same days left; range, median error, bias, fan drawing, forecast-vs-actual table) (202612100130)
- Minor · FR-SIMP-07, FR-AN-21.

## CR-2026-248 · Phase II wave 1 for Facilitation: alerts by the two-test rule (usual range or 15%) and the indicator dictionary in the analytical reading; opened dictionary entries survive the pane redraw (202612100115)
- Minor · FR-SIMP-06, FR-AN-21.

## CR-2026-247 · Phase II P-08: indicator dictionary in the Transactions analytical reading (Arabic and English name, definition, calculation, source, limits, calculation field) (202612100100)
- Minor · FR-AN-21.

## CR-2026-246 · Phase II P-02: Transactions alerts raised by either test (outside the indicator's usual range, or beyond the fixed 15% / 5 points), with the usual range stated in the alert (202612100045)
- Minor · FR-TSRF-04.

## CR-2026-245 · Phase II P-02: Transactions alerts by each indicator's own usual range (median +/- 2 robust SD of the last 12 weeks) instead of a fixed 15% for all; fixed rule kept for short or flat history (202612100030)
- Minor · FR-TSRF-04, FR-SIMP-06 (wording).

## CR-2026-244 · Phase II P-01: collection bridge in the weekly analysis (why the collected amount changed between two weeks: paid-claim count, average paid claim, penalties) (202612100005)
- Minor · FR-TSRF-03.

## CR-2026-243 · Intelligence in Motion: heat cells with dark figures on a lighter tint (Appointments, Media Monitoring analysis) so every figure meets AA (202612092330)
- Minor · FR-UX-35. web/tl_im_shell.css. Colour only: same values, same hue and order; opt-in only.

## CR-2026-242 · Intelligence in Motion: Media Monitoring negative colour darkened for AA contrast on the negative flag and report button; sweep results for Facilitation and Media Monitoring recorded (202612092310)
- Minor · FR-UX-35. web/tl_im_shell.css. Colour only; opt-in only.

## CR-2026-241 · Intelligence in Motion: executive summary header on Transactions in the same language (no navy block); what-if percentages at AA contrast; findings of the live sweep recorded (202612092250)
- Minor · FR-UX-33. web/tl_im_shell.css. Presentation only; opt-in only.

## CR-2026-240 · Intelligence in Motion menu: keyboard focus returns to the section that was activated even when focus events were not delivered (202612092230)
- Minor · FR-UX-37. web/tl_im_nav.js. Focus handling only; opt-in only.

## CR-2026-239 · Intelligence in Motion menu: no more blanking after opening a section (sections restored in the same turn as the platform's redraw); sliding marker, sliding thumbs, ordered arrival, screen rise; focus kept (202612092210)
- Minor · FR-UX-37 (new), FR-UX-28. web/tl_im_nav.js, web/tl_im_shell.css. Presentation and behaviour of the menu only; same sections and targets; no data, key or permission change; opt-in only.

## CR-2026-238 · Phones, all users: the chats button no longer sits over the ask and voice buttons; floating buttons stand in one column when the chats button floats (202612092150)
- Minor · FR-UX-36 (new), FR-UX-34. web/tl_im_fabs.js. Position only; same buttons and actions; no data, key or permission change.

## CR-2026-237 · Intelligence in Motion: AA contrast for the breadcrumb current page and separator and for the collected total's thousands separators, found by the live scan (202612092130)
- Minor · FR-UX-35. web/tl_im_shell.css. Colour only; opt-in only.

## CR-2026-236 · Intelligence in Motion accessibility pass: home sheets as named groups with their buttons as the keyboard path, 44px sheet buttons on phones, AA contrast for small red labels and the breadcrumb separator on the field; measurements recorded (202612092110)
- Minor · FR-UX-35 (new), FR-UX-29. web/tl_im_home.js, web/tl_im_shell.css. Presentation and semantics only; no value, data, key or permission change.

## CR-2026-235 · Intelligence in Motion on phones: home sheets clear of the floating buttons, Media Monitoring topic tabs on one scrolling line; English wording of the weekly pace sentence (202612092050)
- Minor · FR-UX-34. web/tl_im_shell.css, web/tl_en.js. Presentation and one English phrase; no value, data, key or permission change.

## CR-2026-234 · Intelligence in Motion: phone floating buttons in one column, hidden while scrolling down (202612092030)
- Minor · FR-UX-34 (new). web/tl_im_fabs.js (new), web/tl_im_shell.css, web/index.html. Presentation only: same buttons and actions; no data, key or permission change; opt-in only.

## CR-2026-233 · Intelligence in Motion: Transactions collected total as the figure in focus on the field; Media Monitoring in the same optical language (202612092010)
- Major · FR-UX-33 (new), FR-UX-30. web/tl_im_shell.css. Presentation only; same values and controls; no data, key or permission change; opt-in only.

## CR-2026-232 · Intelligence in Motion: home actions restored on wide screens (hidden since CR-2026-223) and placed beside the weekly news; analysis screens in the same optical language as the home; phone actions wrap (202612091950)
- Major · FR-UX-30 (rewritten), FR-UX-31. web/tl_im_shell.css. Presentation only; restores existing actions; no value, data, key or permission change; opt-in only.

## CR-2026-231 · Organisation marks: ministry and authority first and larger, eTax after them and smaller, on the sign-in band, the home footer and the side-menu block (all users) (202612091930)
- Minor · FR-UX-32 (new), FR-UX-31. web/tl_orglogos.js, web/tl_im_shell.css. Presentation only: order and size of the marks; the sign-in form and its logic are untouched.

## CR-2026-230 · Intelligence in Motion home footer: ministry and authority marks first and larger, eTax mark after them, smaller and without the white plate (202612091910)
- Minor · FR-UX-31. web/tl_im_shell.css. Presentation only; opt-in only.

## CR-2026-229 · Intelligence in Motion home fits one screen on desktop: stage sized by window height, weekly news and actions in one band, one-line footer (202612091850)
- Minor · FR-UX-31 (new), FR-UX-29. web/tl_im_shell.css. Layout only; no value, data, key or permission change; opt-in only.

## CR-2026-228 · Intelligence in Motion home: the unlabeled lines on the sheets are replaced by captioned bars of the last weeks from zero, newest week in red; the home tile exposes the series it already draws (202612091830)
- Minor · FR-UX-29. web/tl_home2.js (data-v on the existing line), web/tl_im_home.js, web/tl_im_shell.css. Presentation only: the same aggregated weekly values the tile already plots; no new data, key or permission change.

## CR-2026-227 · Intelligence in Motion home: the measuring scale names weeks only when the tile's own line is weekly; any other line is described as readings (202612091810)
- Minor · FR-UX-29. web/tl_im_home.js. Wording only; no value, data, key or permission change.

## CR-2026-226 · Intelligence in Motion: home in the optical composition chosen by the owner (figure in focus with brackets and measuring scale, platforms as sheets); replaces the architectural home of CR-2026-223 (202612091750)
- Major · FR-UX-29 (rewritten), ADR-0009. web/tl_im_home.js, web/tl_im_shell.css. Presentation only: every value, line and button is read from the existing home tiles; no calculation, data, key or permission change; opt-in only (unassigned user checked locally).

## CR-2026-225 · Intelligence in Motion: the weekly figure in focus lists counts only (the latest week's rejection rate is left out: its decisions are incomplete) (202612091730)
- Minor · FR-UX-30, FR-SIMP-06. web/tl_im_focus.js. Found on the live platform with real data; opt-in only.

## CR-2026-224 · Intelligence in Motion: selected language on analysis screens (ruled sections, Facilitation weekly figure in focus with brackets and measuring scale, magnified table row); one numeral form on the home stage (202612091720)
- Major · FR-UX-30 (new), FR-UX-20, FR-UX-24, FR-UX-29, ADR-0009. New web/tl_im_focus.js, web/index.html (script tag), web/tl_im_shell.css, web/tl_im_home.js (digits shown in one form, values unchanged). Presentation only: figures read from the screen's own table and SIMP_MODEL; no calculation, data, key or permission change; opt-in only (unassigned user checked locally).

## CR-2026-223 · Intelligence in Motion: home in the selected architectural language (figure on a rule with its weekly line, numbered platform index) (202612091700)
- Major · FR-UX-29 (new), FR-UX-18, FR-UX-21, ADR-0009. New web/tl_im_home.js, web/index.html (script tag), web/tl_im_shell.css. Presentation only: every value and button is read from the existing home tiles; no calculation, data, key or permission change; falls back to the previous home when tiles are absent; opt-in only (unassigned user checked locally).

## CR-2026-222 · Facilitation analytical reading: English for the alert period line, alert sentence order that reads well in both languages (202612091640)
- Minor · FR-SIMP-06. web/simp_app.js (order of two spans), web/tl_en.js (one template). Found on the live platform in English.

## CR-2026-221 · Intelligence in Motion: on phones the bottom bar carries the six sections (it listed the old items), and the sections row in the page is not repeated (202612091630)
- Minor · FR-UX-28, FR-UX-25. web/tl_im_nav.js. Found on the live platform at phone width; opt-in only (unassigned user checked locally: previous bar).

## CR-2026-220 · Facilitation analytical reading: alerts on application counts only; acceptance and rejection left out because the latest week is not fully decided (stated on screen with the pending count) (202612091615)
- Minor · FR-SIMP-06. web/simp_app.js, web/tl_en.js. Found on the live platform with real data right after CR-2026-219: decisions are counted by submission week, so the latest week always looked lower; no data or calculation change elsewhere.

## CR-2026-219 · Facilitation: analytical reading screen (this week's alerts with the Transactions rule, three key messages); unified menu puts the reading under Overview in both platforms (202612091605)
- Major · FR-SIMP-06 (new), FR-UX-28, FR-SIMP-01. web/simp_app.js (new pane s19, read-only, existing aggregates only), web/tl_v2.js and web/tl_pro.js (menu group), web/tl_im_nav.js, web/tl_en.js (English phrases). No data, pipeline, key or vault schema change; no existing calculation changed.

## CR-2026-218 · Intelligence in Motion: unified menu rows no longer hidden on Facilitation (each button in its own wrapper) (202612091550)
- Minor · FR-UX-28. web/tl_im_nav.js, web/tl_im_shell.css. Found on the live platform: the current design treated the new analyses row as the platform tab bar and hid it; opt-in only.

## CR-2026-217 · Intelligence in Motion: one menu shape for Transactions and Facilitation (six sections, analyses, cut switch) (202612091540)
- Major · FR-UX-28 (new), FR-UX-19, FR-UX-23, ADR-0009. New web/tl_im_nav.js, web/index.html (script tag), web/tl_im_shell.css. Navigation only: every entry clicks the platform's own tab; no calculation, data, key or permission change; tabs hidden by permissions stay hidden; opt-in only (unassigned user checked locally: previous menu).

## CR-2026-216 · Intelligence in Motion: one overlay surface, page arrival motion; Media Monitoring no longer throws when the chat is ready before a topic is selected (202612091525)
- Minor · FR-UX-27 (new), FR-UX-24, NFR-ACC-01, ADR-0009. web/tl_im_shell.css (opt-in only); web/mon_tab.js one guard (SH.p) on the tl-chat-ready listener, fixes an uncaught TypeError seen in the live console when the page reloads on #plat-mon; no data, key or permission change.

## CR-2026-215 · Intelligence in Motion: English reads left to right (page frame mirrored, right-pinned text mirrored); admin label no longer says sign-in only; flat counter without glow overflow (202612091510)
- Major · FR-UX-26 (new), FR-UX-17, NFR-ACC-01, ADR-0009. web/tl_im_shell.css, web/tl_im_motion.js, build/remote_admin.js (label text only). No data, key or permission change; opt-in only; Arabic and other designs unchanged (checked locally with an unassigned user).

## CR-2026-214 · Intelligence in Motion: phone layout for platform pages (one page margin, figures never cut, top bar fits), flat stage on Facilitation and Media Monitoring (202612091455)
- Minor · FR-UX-25 (new), FR-UX-19, FR-UX-24, NFR-ACC-01, ADR-0009. CSS only in web/tl_im_shell.css; found on the live platform at phone width with real data; opt-in only.

## CR-2026-213 · Intelligence in Motion: home tiles keep the full width on phones (202612091440)
- Minor · FR-UX-21, NFR-ACC-01. CSS only in web/tl_im_shell.css; found on the live platform at phone width with real data; opt-in only.

## CR-2026-212 · Intelligence in Motion: single title on Media Monitoring, tile logo in the heading row on phones (202612091430)
- Minor · FR-UX-24, FR-UX-21, ADR-0009. CSS only in web/tl_im_shell.css; found on the live platform with real data; opt-in only.

## CR-2026-211 · Intelligence in Motion: Facilitation and Media Monitoring content surfaces (202612091415)
- Minor · FR-UX-24 (new), FR-UX-20, ADR-0009. CSS only in web/tl_im_shell.css, surface properties only; opt-in only.

## CR-2026-210 · Intelligence in Motion: analysis tabs (flat filter bar, table header rule and tabular figures) (202612091400)
- Minor · FR-UX-23 (new), FR-UX-20, ADR-0009. CSS only in web/tl_im_shell.css; opt-in only.

## CR-2026-209 · Intelligence in Motion: header figures as a ruled row, chart tooltip and legend polish (202612091345)
- Minor · FR-UX-22 (new), FR-UX-19, FR-UX-21, ADR-0009. web/tl_im_shell.css and web/tl_im_motion.js; chart defaults only, no series, scale or value change; opt-in only.

## CR-2026-208 · Intelligence in Motion: home with data (tiles as an index, stage line from the real 12-week series) (202612091330)
- Major · FR-UX-21 (new), FR-UX-18, FR-HOME, ADR-0009. web/tl_im_shell.css and web/tl_im_motion.js; reads the series the home already draws, no calculation, data, permission or vault change; opt-in only.

## CR-2026-207 · Intelligence in Motion: content surfaces of the leadership view (hairlines, flat counter, narrative line) (202612091320)
- Minor · FR-UX-20 (new), FR-UX-19, ADR-0009. CSS only in web/tl_im_shell.css, surface properties only (no size or position change), scoped to the opt-in design.

## CR-2026-206 · Intelligence in Motion: platform page shell (header with signal line, underline tabs, side navigation) (202612090310)
- Major · FR-UX-19 (new), FR-UX-17, FR-UX-18, NFR-ACC-01, ADR-0009. CSS only in web/tl_im_shell.css, every rule scoped to the opt-in design; no markup, calculation, data, permission or vault change.

## CR-2026-205 · Intelligence in Motion: lens artwork replaced by large type and one red signal line (owner decision) (202612090300)
- Minor · FR-UX-17, FR-UX-18, NFR-PERF-05. web/tl_optic.js (WebGL lens) removed; the line is CSS only in web/tl_im_auth.css and web/tl_im_shell.css; sign-in entrance moved to web/tl_im_motion.js. Opt-in design only.

## CR-2026-204 · Intelligence in Motion: signed-in shell (top bar, home stage, platform index) (202612090250)
- Major · FR-UX-18 (new), FR-UX-17, NFR-ACC-01, ADR-0009. New file web/tl_im_shell.css, entrance sequence in web/tl_im_motion.js; opt-in only, no markup, calculation, data, permission or vault change.

## CR-2026-203 · Intelligence in Motion: opt-in design per user (ui=motion), design tokens, motion module and optical sign-in screen (202612090240)
- Major · FR-UX-17 (new), FR-UX-15, NFR-ACC-01, ADR-0009. New files web/tl_tokens.css, web/tl_im_auth.css, web/tl_im_motion.js, web/tl_optic.js; build/remote_admin.js adds the option for a user and for a group. No library added, no calculation, data, permission or vault-schema change; users without the assignment see no difference.

## CR-2026-202 · Update centre: files from any device + encrypted facilitation history (202612090222)
- Architectural (owner-approved) · FR-DATA-11 (new), FR-DATA-01, ADR-0015 (new), ADR-0005, RISK-17 (new). «ملفات من أي جهاز» in the update centre reads dropped files in the browser; the Facilitation history is saved encrypted with an admin-derived key in simph/state.json.

## CR-2026-201 · Full English review: missing text, terms and language switching (released 202612090205)
- Minor · FR-UX-16 (new), FR-UX-02, FR-STORY-05. A crawl of every screen in English found 448 Arabic texts left (whole E-invoice tab, admin screens, story settings, notices, tooltips and placeholders, monitoring settings) and 589 untranslated tax-office and 374 activity names. Added `web/tl_en5.js` (408 ISIC activity titles, tax-office/place rules with transliteration fallback, interface texts); «Disposals» renamed «Transactions» in all English text (owner decision); tooltips and placeholders now translate when they change and inside input fields (`tl_en.js`); Arabic-Indic digits in notices shown as Western digits; story player controls translated and the story opens in English for English users (`tl_story.js`); Google map loads in the chosen language (`tsrf_ofcmap.js`); page `lang` follows the choice on the sign-in screen too (`tl_langbtn.js`). Arabic unchanged. Remaining Arabic in English is by design: user and taxpayer names, Arabic-name examples in the story greeting, and Lens (Arabic only).

## CR-2026-200 · Lens design per user + full functional and performance test pass (released 202612090205)
- Major · FR-UX-15 (new), FR-UX-12, FR-UX-13, FR-UX-14, NFR-PERF-02, NFR-PERF-03, NFR-PERF-05, ADR-0009. User bundle `ui` gains the value `lens` (no new top-level vault key): `build/unlock.js` exposes it, `web/tl_lens.js` turns Lens on only for assigned users (temporary return to the current design per session), `build/remote_admin.js` adds the option, the list label and «طبّق على الأعضاء» per group with confirmation; `build/build_single.js` passes `ui` through for test builds. «إدارة المنصة» added to «المزيد» (it was unreachable from the Lens home).
- Fixes found by the test pass: login pressed before the app finished loading was silently ignored on slow networks (now queued with a message, `web/index.html`); idle CPU on phones cut by about 60% (`web/tl_v2.js` no longer reads the text of every large block on each DOM change; Lens header motion moved to a GPU layer); Leaflet NaN errors when leaving the offices map tab (`web/tsrf_ofcmap.js`); negative bar widths on narrow screens (`web/tl_lens.js`); the «اسأل» button did nothing on the home page (`web/tl_ask.js`); top-bar overflow on tablets in the current design; untranslated top-bar labels in English (`web/tl_en3.js`).

## CR-2026-199 · Lens UX and motion across the system (released 202612090205)
- Major · FR-UX-14 (new), FR-UX-12, FR-UX-13, NFR-ACC-01, ADR-0009. New file `web/tl_lens_ux.js`: one-at-a-time notifications, «المزيد» menu and «وضع العرض» presentation mode, single floating button, line icons, Chart.js theme, chart/table switch, unified tables and cards, loading skeleton, first-visit guide, navy login, sliding section indicator, staggered menus, directional transitions. `tl_lens.js` keeps focus when the explore view redraws and catches aborted view transitions. Voice, terms and motion guide in `docs/guides/lens-voice-and-motion.md`. Report palette already matches (no change). No calculation, data, permission or vault change.

## CR-2026-198 · Lens data corrections and missing analytics (released 202612090205)
- Major · FR-AN-20 (new), FR-UX-12, FR-UX-13, FR-UX-10, ADR-0009. Incomplete periods, moving collection rate, payroll breaks, outstanding claims, anomaly flags, goals, per-capita/per-office comparison; tsrf governorate drop alert gated on coverage (tl_imap.js); activity score hidden in Lens; `TL_POP` exposed from tl_leadmap.js. Simp acceptance rate left as is (owner decision).

## CR-2026-197 · Lens platform shell: one 6-section navigation for tsrf, simp and pay + unified views (released 202612090205)
- Major · FR-UX-13 (new), FR-UX-11, FR-UX-06, NFR-ACC-01, ADR-0009, RISK-06. New file `web/tl_lens_plat.js`; original tabs untouched and reachable; no calculation, data, permission or vault change. Payroll regions map groups existing region figures by governorate.

## CR-2026-196 · Lens redesign preview: executive view on home + disposals explore path, opt-in with ?lens (released 202612090205; since CR-2026-200 shown to users assigned Lens by the admin)
- Major · FR-UX-12 (new), FR-UX-04/05/06/07, NFR-ACC-01, NFR-PERF-05, ADR-0009, RISK-06. New file `web/tl_lens.js`; no calculation, data, permission or vault change. Governorate figures by contract date are flagged as partial when they cover <70% of the system figure for the same weeks.

## CR-2026-195 · Studio narration check waits on the data load itself (202612081930)
- Minor · FR-STORY-10.

## CR-2026-194 · Studio narration check waits for the full Facilitation data (202612081915)
- Minor · FR-STORY-10.

## CR-2026-193 · Studio loads full Facilitation data before listing scenes and checking narration; smaller preview on wide screens; voice upload retries transient GitHub errors (202612081900)
- Minor · FR-STORY-10, FR-STORY-02.

## CR-2026-192 · Studio polish: friendly scene names, Latin digits in the data date, download button away from the chat bubble, closer size estimate; no repeated key in a scene's key spec (202612081830)
- Minor · FR-STORY-10.

## CR-2026-191 · Story studio for selected groups: menu layout, scene selection before download, purpose choice; narration encrypted per scene with each platform's key (202612081800)
- Architectural · ADR-0014 · FR-STORY-02, FR-STORY-10.

## CR-2026-190 · Cinematic leadership story, phase 5: map scenes take the gold palette (choropleth, 3D columns, dots, office network, world map); meaning colours unchanged (202612081415)
- Minor · FR-STORY-09.

## CR-2026-189 · Registration channels rows spaced evenly in portrait (202612081345)
- Minor · FR-STORY-09.

## CR-2026-188 · Race names column sized to the longest name (no gap between names and bars) (202612081330)
- Minor · FR-STORY-09.

## CR-2026-187 · Cinematic leadership story, phase 4: governorate and activity races, registration channels and the daily pulse drawn in gold on the backdrop (202612081315)
- Major · FR-STORY-09.

## CR-2026-186 · Vertical milestones timeline ends above the controls and lower third (202612081245)
- Minor · FR-STORY-09.

## CR-2026-185 · Cinematic leadership story, phase 3: charts (weekly columns, ranking, flow, weekly news, milestones, text and forecast) drawn cinematically (202612081230)
- Major · FR-STORY-09.

## CR-2026-184 · Calmer leadership-story backdrop: static camera, no flowing Nile particles, map and Nile nearly hidden behind number scenes (202612081200)
- Minor · FR-STORY-09.

## CR-2026-183 · Cinematic number scenes fit portrait and narrow screens (scale to the smaller side, wrapped labels, 2x2 KPI grid) (202612081145)
- Minor · FR-STORY-09.

## CR-2026-182 · Cinematic leadership story, phase 2: number scenes (big, percentage, counter, KPI cards, citizen journey, two spheres, speed clock) drawn cinematically (202612081130)
- Major · FR-STORY-09.

## CR-2026-181 · Cinematic leadership story, phase 1: one continuous cinematic backdrop (map camera per chapter, light sweeps, gold dust, closing pulse) (202612081045)
- Major · FR-STORY-09.

## CR-2026-180 · Presentation film: full 82s cut (Pulse, Human, Finale acts; Nilometer light rays, gold dust and push-in) (202612081010)
- Minor · FR-STORY-08.

## CR-2026-179 · تجهيز الفيديو في الخلفية: الموسيقى بترجع تعلى بعد ما الراوي يخلص زي العرض الحي (حدث نهاية الصوت بيتطلّع في الوقت الافتراضي) (202612080820)
- Minor · FR-STORY-07.

## CR-2026-178 · فيلم العروض: الرسم بيكمّل بعد ما التجهيز في الخلفية يمسك الوقت (الفيديو كان بيطلع أسود) (202612080810)
- Minor · FR-STORY-08.

## CR-2026-177 · فيلم العروض (نسخة تجريبية): «مقياس النيل الجديد» — الافتتاح بمقياس النيل، النيل نهر بيانات، ومصر بتنوّر بالمحافظات وأعمدة نور، بالعربي والإنجليزي والفرنساوي، في استديو الحكايات (202612080800)
- Major · FR-STORY-08.

## CR-2026-176 · استديو الحكايات: الفيديوهات بتتجهّز واحد ورا التاني (التجربة وضّحت إن اتنين مع بعض ما بيوفّروش وقت وبيأخّروا الأول) (202612080720)
- Minor · FR-STORY-07.

## CR-2026-175 · استديو الحكايات: «للواتساب» 20 صورة/ثانية، فيديوهين بيتجهّزوا في نفس الوقت، ونفس الفيديو لو البيانات ما اتغيّرتش بينزل فورًا من «فيديوهاتي» (202612080710)
- Minor · FR-STORY-07.

## CR-2026-174 · استديو الحكايات: «للواتساب» بيطلع 960×540 والمُرمِّز في الوضع السريع، فتجهيز الفيديو أسرع بكتير (الحكاية نفسها بتترسم بنفس المقاس) (202612080700)
- Minor · FR-STORY-07.

## CR-2026-173 · استديو الحكايات: تجهيز الفيديو أسرع (طابور المُرمِّز أعمق فالرسم ما بيستناش) (202612080650)
- Minor · FR-STORY-07.

## CR-2026-172 · استديو الحكايات: تجهيز الفيديو أسرع: الخلفية (التوهّج والإطار) طبقة لوحدها بتتحدّث كل ثانية، والعناصر المخفية (شريط التقدّم وأزرار التحكم) ما بقتش بتتحسب، فالطبقة المكتوبة بتتعاد بس لما المشهد يتحرك (202612080640)
- Minor · FR-STORY-07.

## CR-2026-171 · استديو الحكايات: تجهيز الفيديو أسرع (الطبقة المكتوبة بتتعمل بس لما تتغيّر، الخرائط والرسومات بتترسم مباشرة، التجهيز بمقاس الفيديو نفسه، وفي «للواتساب» النصوص بتتحدّث كل صورتين) (202612080630)
- Minor · FR-STORY-07.

## CR-2026-170 · المكتبات اللي بتتحمّل وقت الحاجة (الفيديو والـ 3D والـ PDF): بتتجاب من jsDelivr الأول بدل raw.githubusercontent اللي المتصفح بيرفض يشغّل منه سكريبت (كان بيطلع خطأ في الكونسول) (202612080620)
- Minor · NFR.

## CR-2026-169 · استديو الحكايات: شاشة «شغّل الحكاية» كانت بتفضل فوق الفيديو المتجهّز في الخلفية (202612080610)
- Minor · FR-STORY-07.

## CR-2026-168 · استديو الحكايات: الفيديو بيتجهّز في الخلفية جوه نفس الصفحة (من غير إذن تصوير ولا نوافذ ولا تشغيل قدام المستخدم)، طابور لكذا فيديو بشريط نسبة لكل واحد، والملف MP4 باسم المنصة واللغة والتاريخ (202612080600)
- Major · FR-STORY-07 · ADR-0013.

## CR-2026-167 · استديو الحكايات: التنزيل في الخلفية (نافذة تسجيل صغيرة لكل فيديو وشريط نسبة في الصفحة)، أكتر من فيديو في نفس الوقت، والملف باسم المنصة واللغة والتاريخ (202612080500)
- Major · FR-STORY-07 · ADR-0013.

## CR-2026-166 · استديو الحكايات: اختيار الجودة («للواتساب» ملف أقل من 50 ميجا يتشارك على طول، و«عالية» للشاشات)، والمشاركة لفيديو أكبر من 50 ميجا بتنزّله وتفتح واتساب بدل رسالة Permission denied (202612080440)
- Minor · FR-STORY-07.

## CR-2026-165 · استديو الحكايات: وقت التنزيل شريط المنصة والأزرار العايمة بيستخبوا، وما يفضلش على الشاشة غير المعاينة والعداد (202612080430)
- Minor · FR-STORY-07.

## CR-2026-164 · استديو الحكايات: شريط التمرير اللي كان بيظهر على طرف الفيديو اتشال من المعاينة ونافذة التسجيل (202612080420)
- Minor · FR-STORY-07.

## CR-2026-163 · استديو الحكايات: المعاينة بتدخل بحساب الأدمن المفتوح فورًا من غير تسجيل دخول تاني، والفيديو بيتسجّل بصوته من تراك صوت الحكاية نفسها (الراوي والمؤثرات والموسيقى) (202612080410)
- Major · FR-STORY-07 · ADR-0013.

## CR-2026-162 · الحكاية: عنوان مشهد البايعين والمستعلمين في الشريط السفلي، وخطأ في الكونسول لما تتقفل الحكاية والصوت شغال (202612080400)
- Minor · FR-STORY-06.

## CR-2026-161 · مشهد «الموقف من الإطلاق»: كارت مدفوعات الضريبة كان بياخد تنسيق مشهد البايعين والمستعلمين (تعارض اسم الكلاس d2)؛ اتغيّر لـ du2 (202612080350)
- Minor · FR-STORY-06.

## CR-2026-160 · استديو الحكايات: المعاينة بمقاسها الحقيقي مصغّرة، والتنزيل بيكبّر المعاينة لملء الشاشة مع عداد وزرار إلغاء (202612080340)
- Minor · FR-STORY-07 · ADR-0013.

## CR-2026-159 · استديو الحكايات: شاشة معاينة جوه الصفحة، زرار تنزيل بعداد نسبة، اللغة المختارة بتتلوّن، ومشهد المستعلمين عن مخالصة التصرفات (202612080330)
- Major · FR-STORY-07 · ADR-0013.

## CR-2026-158 · الحكايات: جملة «كمّلوا لعملية تصرف» تحت الحلقة في مشهد القنوات علشان كل حاجة تبان (202612080320)
- Minor · FR-STORY-06.

## CR-2026-157 · الحكايات: مشهد قنوات التسجيل جوه الإطار والعنوان والجمل ظاهرين (202612080310)
- Minor · FR-STORY-06.

## CR-2026-156 · الحكايات: تصميم جديد لمشهد قنوات التسجيل (حلقة النصيب + صف لكل قناة بخط اتجاه) (202612080300)
- Minor · FR-STORY-06.

## CR-2026-155 · استديو الحكايات: قايمة الحكايات بتتبني لوحدها من الحكايات المتفعّلة (وأي حكاية جديدة بتظهر تلقائي) (202612080250)
- Minor · FR-STORY-07.

## CR-2026-154 · استديو الحكايات: تبويب في الشريط العلوي للأدمن لاختيار الحكاية واللغة والنسخة والمقاس، معاينة وتسجيل، ومكتبة فيديوهات على الجهاز بتنزيل ومشاركة على واتساب (202612080240)
- Major · FR-STORY-07 · ADR-0013.

## CR-2026-153 · الحكايات: شيل «مصر بالليل» من كل الحكايات و«المواعيد الجاية» من التصرفات، وظبط كارت الضريبة في «الموقف من الإطلاق» (202612080230)
- Minor · FR-STORY-06.

## CR-2026-152 · استوديو الفيديو: الهيدر في الطولي 9:16 (اللوجو فوق واسم المنصة تحته)، الحكاية فوق أي عنصر تاني أثناء التسجيل، والكروت على قد عددها (202612080220)
- Minor · FR-STORY-07.

## CR-2026-151 · استوديو الفيديو: النافذة بتتعرف باسمها (tlstudio) بدل الرابط، ورسالة واضحة لو المتصفح منع النافذة (202612080210)
- Minor · FR-STORY-07.

## CR-2026-150 · استوديو الفيديو الأسبوعي: تصدير MP4 بمقاسين (16:9 و9:16)، نسخة داخلية وخارجية من غير أرقام فلوس، سجل تصدير وتنبيه أسبوعي (ADR-0013) (202612080200)
- Architectural · FR-STORY-07 · ADR-0013.

## CR-2026-149 · الحكايات: نبض التشغيل بقى تقويم شهور بمربعات أكبر وألوان أوضح (202612080150)
- Minor · FR-STORY-06.

## CR-2026-148 · الحكايات: أرقام محطات الطريق أنضف، والماشي فوق المحطات، وخط المحطات من اليمين بالعربي (202612080140)
- Minor · FR-STORY-06.

## CR-2026-147 · الحكايات م-د وهـ: محطات الطريق، رحلة مواطن، بايعين ومستعلمين، أفراد وشركات، انتقال الخرايط، نبضة الإيقاع، ومونتاج الختام (202612080130)
- Minor · FR-STORY-06.

## CR-2026-145 · الحكايات م-ج: النقلة من الفضاء، نهر المتحصلات، نبض التشغيل، قبل وبعد، ومذنّبات الأقواس (202612080110)
- Minor · FR-STORY-06.

## CR-2026-144 · الحكايات م-ب: أسماء القطاعات جوه بلاطاتها، وعنوان المجرّة أقصر بالإنجليزي والفرنساوي (202612080100)
- Minor · FR-STORY-06.

## CR-2026-143 · الحكايات م-ب: ساعة القرار بمؤشر على الحافة، المجرّة جوه إطارها، والفسيفساء من اليمين بالعربي (202612080050)
- Minor · FR-STORY-06.

## CR-2026-142 · الحكايات م-ب: عدّاد الطلبات الميكانيكي، ساعة القرار، مجرّة الأنشطة، وفسيفساء القطاعات (202612080040)
- Minor · FR-STORY-06.

## CR-2026-141 · الحكايات: فترة التشغيل تاني مشهد في التصرفات، وترتيب المشاهد بالسحب والأسهم من إدارة المنصة (story.order) (202612080030)
- Minor · FR-STORY-06.

## CR-2026-140 · الحكايات م-أ: أسماء الأنشطة كاملة في السباق، وآخر أسبوع ناقص ما يظهرش في رسم القنوات (202612080020)
- Minor · FR-STORY-06.

## CR-2026-139 · الحكايات م-أ: ظبط مقاسات مشهد القنوات والأرقام الكبيرة في الجديد الأسبوع ده (202612080010)
- Minor · FR-STORY-06.

## CR-2026-138 · الحكايات م-أ: سباق المحافظات يبدأ من رصيد ما قبل الإطلاق، وتشغيل سباق الأنشطة (202612080000)
- Minor · FR-STORY-06.

## CR-2026-137 · الحكايات م-أ: الجديد الأسبوع ده، قنوات التسجيل (الموبايل في المقدمة)، وسباق المحافظات وسباق الأنشطة (202612072350)
- Minor · FR-STORY-06.

## CR-2026-136 · مراجعة الحكايات: عناوين مشاهد الخرايط أصغر ومحصورة بعيد عن اللوجو، وإجمالي المتحصلات بالإنجليزي (202612072340)
- Minor · FR-STORY-05.

## CR-2026-135 · مراجعة الحكايات: خرايط المشاهد ما تطلعش على اللوجو، قائمة المحافظات من الشمال لليمين بالإنجليزي، والمتحصلات في لقطة المنصتين (202612072330)
- Minor · FR-STORY-05.

## CR-2026-134 · الحكايات بالإنجليزي والفرنساوي: أسماء الدول على خريطة «من العالم لمصر» وعدد المحافظات في شبكة المأموريات (202612072320)
- Minor · FR-STORY-05.

## CR-2026-133 · حكاية القيادة بالإنجليزي: المتحصلات ووحدات الأرقام في مشهد المنصات (202612072310)
- Minor · FR-STORY-05.

## CR-2026-132 · الحكايات بالإنجليزي: أسماء المحافظات على الخرايط، اتجاه الكلام في الرسوم، وتنسيق الأرقام (202612072300)
- Minor · FR-STORY-05.

## CR-2026-131 · الحكايات بالإنجليزي: اللوجوهات على الشمال، in progress، وخريطة المحافظات بتتلوّن صح (202612072250)
- Minor · FR-STORY-05.

## CR-2026-130 · الحكايات بالإنجليزي: اتجاه من الشمال لليمين، Transactions بدل Disposals، وترجمة باقي الكلام العربي والوحدات (202612072240)
- Minor · FR-STORY-05.

## CR-2026-129 · الحكايات م3: إنجليزي وفرنساوي للتصرفات والتسهيلات والقيادة (اختيار اللغة، أسماء المحافظات والأنشطة ISIC، ملفات صوت لكل لغة) (202612072230)
- Major · FR-STORY-05.

## CR-2026-128 · الحكاية: شيل الترجمة المكتوبة تحت الشاشة (202612072140)
- Minor · FR-STORY-04.

## CR-2026-127 · الحكايات م2: ترجمة كاريوكي، لمعة على اللوجوهات وحركة الافتتاح، لحظة الذروة الذهبية على أكبر رقم (202612072130)
- Minor · FR-STORY-04.

## CR-2026-126 · حكاية التسهيلات: «تم قبول/مقبولة» بدل «اتقبلت» علشان النطق، و«ظهرت أول نقطة نور» بدل «اتولّعت» (202612072115)
- Minor · FR-STORY-04.

## CR-2026-125 · خريطة النشاط المميّز: أكبر 8 محافظات علشان القايمة ما تدخلش في التعليق (202612072105)
- Minor · FR-STORY-04.

## CR-2026-124 · خريطة النشاط المميّز: المحافظات بتنوّر واحدة واحدة والأسامي في قايمة جنب الخريطة (كاملة) (202612072055)
- Minor · FR-STORY-04.

## CR-2026-123 · حكاية التسهيلات: شيل خريطة لكل 100 ألف، خريطة القطاعات، أكبر 3 أنشطة متركّزة فين، النشاط المميّز على الخريطة، صوت لمصر بتنوّر (202612072040)
- Minor · FR-STORY-04.

## CR-2026-122 · مشهد «الخريطة بتتملي»: بيبدأ من إطلاق المنظومة (أغسطس) بدل يونيو (202612072010)
- Minor · FR-STORY-04.

## CR-2026-121 · الحكاية: ملفات الصوت بتتحمّل من raw الأول للمستخدمين (أسرع) (202612071955)
- Minor · FR-STORY-02.

## CR-2026-120 · الحكاية: مهلة لتحميل ملفات الصوت علشان ما تعلقش لو api.github.com بطيء (202612071945)
- Minor · FR-STORY-02.

## CR-2026-119 · الحكاية: المشاهد بتبدأ تحت اللوجوهات علشان العناوين ما تدخلش فيها (202612071930)
- Minor · FR-STORY-04.

## CR-2026-118 · مسار المستخدم: الرقم و«لسه ما كمّلش» في سطرين علشان ما يدخلوش في بعض (202612071920)
- Minor · FR-UX-06.

## CR-2026-117 · حكاية التسهيلات: سنة بداية التشغيل الفعلي، أسماء الأنشطة كاملة، شيل مشهد الفاتورة والإيصال، خريطتين تفاعليتين للطلبات (202612071910)
- Minor · FR-STORY-04.

## CR-2026-116 · الحكاية: لوجو المصلحة على الشمال فعلًا (202612071840)
- Minor · FR-STORY-04.

## CR-2026-115 · الحكاية: افتتاح وختام من غير تكرار، اسم المنصة كاملًا في الافتتاح والختام والركن، رقم الإصدار، والتحية بالمنصة (202612071830)
- Minor · FR-STORY-04.

## CR-2026-114 · مسار المستخدم: «خرج» بقت «لسه ما كمّلش» في كل الرسومات والحكاية (202612071815)
- Minor · FR-UX-06.

## CR-2026-113 · الحكاية: لوجو eTax أصغر (202612071805)
- Minor · FR-STORY-04.

## CR-2026-112 · الحكاية: لوجو المصلحة على أقصى الشمال وأكبر شوية من eTax (202612071800)
- Minor · FR-STORY-04.

## CR-2026-111 · الحكاية: لوجو eTax كان متخبي بقاعدة CSS عامة، واللوجوهين بقوا أكبر وبنفس الحجم (202612071750)
- Minor · FR-STORY-04.

## CR-2026-110 · حكاية التسهيلات: النشاط المميّز والأسرع نموًا على أنشطة ليها حجم معتبر بس (202612071730)
- Minor · FR-STORY-04.

## CR-2026-109 · حكايات م1: تواريخ نمو الأنشطة، شيل «أنشطة أخرى»، النشاط المميّز لكل محافظة، شيل مقارنة التحصيل وأيام الحجز اللي فاتت (202612071715)
- Minor · FR-STORY-04.

## CR-2026-108 · نمو الأنشطة في حكاية التسهيلات بيتحسب من سجلات الممولين الموجودة دلوقتي (مش مستني تحديث) (202612071645)
- Minor · FR-STORY-04.

## CR-2026-107 · الحكايات م1: لوجو المصلحة و eTax، حكاية التسهيلات الجديدة (الأنشطة، من غير ساب/اكسيل والسلبي)، افتتاح التصرفات بالتشغيل التجريبي، نمو الأنشطة في الـETL (202612071630)
- Major · FR-STORY-04.

## CR-2026-106 · حكاية الرصد: جملة المزاج لما السلبي صفر، وشيل «أخبار» من القضايا والإنذارات (202612071425)
- Minor · FR-UX-06.

## CR-2026-105 · الرئيسية: شيل كارت «محتاج انتباهك»، وأخبار الأسبوع بقت بعرض الصفحة (202612071415)
- Minor · FR-UX-06.

## CR-2026-104 · حكاية الرصد: شيل الضرائب العقارية المقفولة منها (202612071405)
- Minor · FR-UX-06.

## CR-2026-103 · حكاية التسهيلات بقت متكلمة: نص لكل مشهد (الإجمالي، القبول، المسار، المنظومتين، الأسابيع، الأفراد والشركات، النشاط، السرعة، الختام) (202612071330)
- Minor · FR-UX-06.

## CR-2026-102 · شاشة «اسأل البيانات» أكبر: عرض 640 وطول ثابت، والأسئلة المقترحة في سطر واحد بيتسحب (202612071300)
- Minor · FR-UX-06.

## CR-2026-101 · زرار «اسأل البيانات» في التصرفات ما كانش بيفتح حاجة؛ بقى يفتح المساعد الموحد زي باقي المنصات (202612071245)
- Minor · FR-UX-06.

## CR-2026-100 · للعرض: شيل اقتراح «المحافظة نزلت عن معدلها» من الخريطة التفاعلية، ولوحة الفرصة الضايعة، وقايمة الأقل من صورة الخريطة (202612071230)
- Minor · FR-UX-06.

## CR-2026-099 · باقي ترجمة الرصد (رسائل فاضية، اقترح رد، أسماء الجهات الرسمية) (202612071215)
- Minor · FR-UX-06.

## CR-2026-098 · ترجمة الخريطة التفاعلية وغرفة العمليات وماذا لو + شيل (100 = متوسط مصر) من عنوان المؤشر (202612071200)
- Minor · FR-UX-06.

## CR-2026-097 · ترجمة الرصد الإعلامي للإنجليزي (التحليل، غرفة الفيديو، تفاعل فيسبوك، مركز الكلمات، التقرير) + تبويبين التسهيلات الجداد (202612071140)
- Minor · FR-UX-06.

## CR-2026-096 · زرار اللغة في الشريط العلوي: English كان أبيض على أبيض ومش باين (202612071115)
- Minor · FR-UX-06.

## CR-2026-095 · تحديث البيانات: مجلد تحليل بيانات التسجيل يقرا أحدث شيت مسجلين + أحدث شيت عمليات تصرف ويبني الخريطة كاملة (202612071100)
- Minor · FR-TSRF-GEO.

## CR-2026-092 · التسهيلات: «البحث بالنشاط» في تبويب لوحده ومعاه جدول الممولين (202612071000)
- Minor · FR-SIMP-04.

## CR-2026-091 · التسهيلات: ترتيب قايمة اختيار النشاط (202612070945)
- Minor · FR-SIMP-04.

## CR-2026-090 · التصرفات: إخفاء «المديونية والتقسيمات» (الأقسام الجديدة كانت بتعرض التبويبات المخفية) (202612070930)
- Minor · FR-UX.

## CR-2026-089 · غرفة العمليات: لوحة الحالة تحت وبتتصغّر + شيل قايمة «الأقل» من الخريطة (202612070915)
- Minor · FR-GEO.

## CR-2026-088 · دمج عرض الوزير وجولة الوزير في زرار «جولة الخريطة» + افتتاحية أبسط (202612070900)
- Minor · FR-GEO.

## CR-2026-087 · جولة الخريطة: جملة الختام من غير تاريخ عشان الصوت ما يتغيرش كل يوم (202612070845)
- Minor · FR-GEO.

## CR-2026-086 · جولة الخريطة وغرفة العمليات: الأعلى بس من غير أقل تفاعل (202612070830)
- Minor · FR-GEO.

## CR-2026-085 · صوت جولة الخريطة وحكاية القيادة بمفتاح التصرفات (العقارية مقفولة) (202612070815)
- Architectural (key choice for story pack) · owner-requested · ADR-0009 note.

## CR-2026-084 · ماذا لو: اللوح تحت عشان الدلتا تبان + غرفة العمليات: التسهيلات وتنبيهات المنظومات (202612070800)
- Minor · FR-GEO.

## CR-2026-083 · غرفة العمليات: لوحة حالة المنظومات + تنبيهات حية + شريط رسمي + شاشة ثابتة (202612062130)
- Major · FR-GEO · session idle exempt in ops fullscreen.

## CR-2026-082 · خريطة مصر الضريبية: عرض الوزير بالصوت + ماذا لو وسّعنا التصرفات على الخريطة (202612062100)
- Major · FR-TSRF-SIM-02 · FR-GEO.

## CR-2026-080 · توحيد المصطلحات: متصرف بدل بائع، وعمليات التصرف بدل عمليات البيع (202612042100)
- Minor · FR-UX.

## CR-2026-079 · خريطة المأموريات: أقل محافظة في النطاق بقت متلونة (القليوبية) (202612042020)
- Minor · FR-GEO.

## CR-2026-078 · محاكي التوسّع: شرح مكتوب للاستخدام (202612042010)
- Minor · FR-TSRF-SIM-02.

## CR-2026-077 · محاكي التوسّع: من غير مدة ولا منحنى، أرقام شهرية بسيطة (202612042000)
- Minor · FR-UX-06.

## CR-2026-076 · محاكي التوسّع: المعدل من أسابيع المنظومة + لكل 100 ألف ساكن (202612041950)
- Minor · FR-UX-06.

## CR-2026-075 · التصرفات: الخريطة بمحافظة مأمورية البائع + محاكي التوسّع لمحافظات جديدة (202612041930)
- Minor · FR-UX-06.

## CR-2026-074 · اللوجوهات مدمجة في التطبيق + شيل لوجو العقارية وإي فاينانس (202612041630)
- Minor · FR-UX-06.

## CR-2026-073 · التسهيلات: قراءة شيت البوابة بذاكرة أقل (202612041615)
- Minor · FR-UX-06.

## CR-2026-072 · التسهيلات: موقف الممولين من بوابة الفاتورة والإيصال + تبويب المسجلين في الفاتورة (202612041600)
- Minor · FR-UX-06.

## CR-2026-071 · خرائط التصرفات: قبول تقرير عمليات التصرف بالعناوين العربي الجديدة (202612031650)
- Minor · FR-UX-06.

## CR-2026-070 · التسهيلات: ربط أنشطة اكسيل بكود ساب بالاسم المطبّع (202612031345)
- Minor · FR-UX-06.

## CR-2026-069 · التسهيلات: اختيار الأنشطة وتصدير الشركات Excel (202612031330)
- Minor · FR-UX-06.

## CR-2026-068 · آخر تصليحات الترجمة: كارت الرصد ورسالة الدخول (202612022200)
- Minor · FR-UX-06.

## CR-2026-067 · ترجمة التلميحات بالأرقام والشهور + أرقام عادي في الإنجليزي + صفحة المواعيد (202612022140)
- Minor · FR-UX-06.

## CR-2026-066 · ترجمة رسائل الشرح والتلميحات وتلميحات الرسوم البيانية في الإنجليزي (202612022110)
- Minor · FR-UX-06.

## CR-2026-065 · ترجمة صفحة الأجانب والجنسيات (202612022050)
- Minor · FR-UX-06.

## CR-2026-064 · ترجمة عناوين ومفاتيح الرسوم البيانية في الإنجليزي (202612022040)
- Minor · FR-UX-06.

## CR-2026-063 · ترجمة رأس المنصات والخريطة والأرقام الهندي في الإنجليزي (202612022000)
- Minor · FR-UX-06.

## CR-2026-062 · ترجمة إنجليزي لشاشات الخريطة والرئيسية الجديدة + أداة فحص TL_EN_MISS (202612021945)
- Minor · FR-UX-06.

## CR-2026-061 · قفل منصة الضرائب العقارية للكل لحد إشعار المالك (202612021930)
- Minor · FR-UX-06.

## CR-2026-060 · خريطة مصر الضريبية: الفرصة الضايعة، كارت المحافظة، الطالعين والنازلين، الأقاليم، المقارنة، تصدير صورة (202612021900)
- Minor · FR-UX-06.

## CR-2026-059 · خريطة مصر الضريبية: وضع فاتح افتراضي، كروت من غير قص، خطوط التصرفات، وإخفاء المنظومات اللي مش في الحساب (202612021800)
- Minor · FR-UX-06.

## CR-2026-058 · عاجل: الخرائط التفاعلية كانت واقفة (كود تحذير الطزاجة اتحط في نص بناء الخريطة) (202612020030)
- Minor · FR-UX-06.

## CR-2026-057 · تنبيهات استثناء: محافظة نشاطها الأسبوعي نزل 40% أو أكتر (الضرائب العقارية) (202612020015)
- Minor · FR-UX-06.

## CR-2026-056 · «اسأل»: أول محافظة في الإجابة هي اللي بتتفتح على الخريطة (202612020000)
- Minor · FR-UX-06.

## CR-2026-054 · صفحة حالة البيانات + «اسأل» بيفتح المحافظة على الخريطة (202612012345)
- Minor · FR-UX-06.

## CR-2026-053 · الأقسام الموحّدة: إعادة كتابة أبسط ومستقرة (مكان ثابت تحت البانر، ومن غير أخطاء) (202612012310)
- Minor · FR-UX-06.

## CR-2026-052 · الأقسام الموحّدة: القسم بيتحسب من اسم التبويب دايماً (202612012250)
- Minor · FR-UX-06.

## CR-2026-051 · الأقسام الموحّدة: الأزرار بتدوّر على صف التبويبات الحالي (202612012235)
- Minor · FR-UX-06.

## CR-2026-050 · الأقسام الموحّدة: القسم المختار ما يرجعش لوحده (202612012215)
- Minor · FR-UX-06.

## CR-2026-049 · الأقسام الموحّدة: منع تكرار صف التبويبات (202612012200)
- Minor · FR-UX-06.

## CR-2026-048 · الأقسام الموحّدة: البانر بيتبع التبويب المختار (202612012140)
- Minor · FR-UX-06.

## CR-2026-047 · الأقسام الموحّدة: صف تبويبات تحت كل قسم + الخرائط التفاعلية تحت «الخريطة» (202612012120)
- Minor · FR-UX-06.

## CR-2026-046 · نفس الأقسام في كل منصة: نظرة عامة · الخريطة · التحليل · التوقع وماذا لو · التقارير والبيانات (202612012100)
- Minor · FR-UX-06.

## CR-2026-045 · لغة حركة واحدة: تقليل الحركة بيوقف كل الحركات في كل المنصات (202612012045)
- Minor · FR-UX-06.

## CR-2026-044 · تصميم واحد للكل: «العالمي 2027» بقى الافتراضي، والقديم احتياطي (ui=legacy أو ?legacy) (202612012030)
- Minor · FR-UX-06.

## CR-2026-042 · مؤشر طزاجة على الخرايط + قاموس المؤشرات لكل المنصات والهيدر (202612012015)
- Minor · FR-UX-06.

## CR-2026-041 · خريطة مصر الضريبية: اسم كلاس عداد المأموريات (202612011940)
- Minor · FR-UX-06.

## CR-2026-040 · خريطة مصر الضريبية: طبقة المأموريات بإحداثياتها المنشورة (202612011930)
- Minor · FR-UX-06.

## CR-2026-039 · غرفة العمليات على الشاشات الضيقة: الخريطة لوحدها وكارت المنظومة الحالية بس (202612011905)
- Minor · FR-UX-06.

## CR-2026-039 · غرفة العمليات على الشاشات الضيقة: الخريطة لوحدها وكارت المنظومة الحالية بس (202612011900)
- Minor · FR-UX-06.

## CR-2026-038 · غرفة العمليات الموحّدة على خريطة مصر الضريبية (202612011850)
- Minor · FR-UX-06.

## CR-2026-037 · ملخص الصباح بيعرض أعلى وأقل محافظة تفاعلاً من خريطة مصر الضريبية وزرار يفتحها (202612011830)
- Minor · FR-UX-06.

## CR-2026-036 · جولة خريطة مصر الضريبية: الضرائب العقارية كانت ناقصة (202612011810)
- Minor · FR-UX-06.

## CR-2026-035 · بيانات المنصات بتتضغط gzip قبل التشفير (z:1): الـ vault هيصغر حوالي 10 مرات بعد ما البيانات تتنشر تاني (202612011800)
- Minor · FR-UX-06.

## CR-2026-034 · المكتبات التقيلة (3D وPowerPoint وPDF) بتتحمّل وقت الحاجة بس: الأبلكيشن أصغر 1.45 ميجا (ADR-0011) (202612011700)
- Minor · FR-UX-06.

## CR-2026-032 · خريطة مصر الضريبية: جولة الوزير بالصوت على كل المنظومات وزرار فيلم الانتشار (202612011630)
- Minor · FR-UX-06.

## CR-2026-031 · أهداف المنظومات متشفّرة في vault.goals (ADR-0010) ومقياس «الهدف» في خريطة مصر الضريبية (202612011600)
- Minor · FR-UX-06.

## CR-2026-030 · خريطة مصر الضريبية: شكل أحسن على الشاشات الضيقة (202612011530)
- Minor · FR-UX-06.

## CR-2026-029 · خريطة مصر الضريبية: مؤشر التفاعل بالسكان، تلوين وترتيب لكل منظومة، والتصرفات بالمحافظة (202612011500)
- Minor · FR-UX-06.

## CR-2026-028 · الخرائط: اللوحات بتتسحب وتتكبّر، والأجانب بقت تتعرض 3D (202612010215)
- Minor · FR-UX-06.

## CR-2026-027 · جولة الوزير بصوت ElevenLabs المعتمد (بيتسجّل مع حكاية المنصة) (202612010200)
- Minor · FR-UX-06.

## CR-2026-026 · كارت المحافظة: أسماء المأموريات مختصرة (202612010145)
- Minor · FR-UX-06.

## CR-2026-025 · كارت المحافظة: زراير المأموريات كانت راكبة فوق بعض، اتجاه 4 أسابيع، الهدف بكلام واضح، من غير خط (202612010135)
- Minor · FR-UX-06.

## CR-2026-024 · الخرائط: جولة الوزير بالصوت، كارت المحافظة بالمأموريات، إشارة المرور للهدف، تعليقات شريط الزمن (202612010120)
- Minor · FR-UX-06.

## CR-2026-023 · الخرائط التفاعلية: 31 نمط بقوا 14 متقسمين على أسئلة واضحة، وشيل الصوت والمكبّر (202612010035)
- Minor · FR-UX-06.

## CR-2026-022 · مواضيع الرصد: صلاحية الجدول + قراءة الرد (موضوع مصلحة الضرائب المصرية) (202612010020)
- Minor · FR-UX-06.

## CR-2026-021 · مشاهد الحكاية الصامتة ما تتبعتش للتسجيل (202612010005)
- Minor · FR-UX-06.

## CR-2026-020 · تلاف بالمصري + بانر الرصد على التبويبات الصح (202611302350)
- Minor · FR-UX-06.

## CR-2026-019 · بانر المنصة في أول تبويب بس (202611302330)
- Minor · FR-UX-06.

## CR-2026-018 · زرار عربي/EN واضح في التصميم العالمي (202611302310)
- Minor · FR-UX-06. نص الزرار كان أبيض على أبيض؛ بقى كحلي على أبيض في كل المنصات.

## CR-2026-017 · نطق أرقام الحكاية بالعامية + صوت حكاية الرصد (202611302300)
- Minor · FR-STORY-03 (جديد)، FR-STORY-01/02.
- كل رقم في النص المنطوق بيتقرّب لأقرب رقم صحيح في أكبر وحدة وقبله «حوالي»، ويتكتب بالكلام المصري (تلاتة، مية، تلات ملايين، في المية) بدل الفصحى.
- حكاية الرصد الإعلامي اتضافت للأصوات؛ صوتها متشفّر بمفتاح كل منصة في `story/mon-<منصة>.json` (نفس قاعدة مفتاح لكل منصة).
- الأصوات القديمة بتتعلّم إنها قديمة تلقائياً (البصمة اتغيّرت) ولازم تتسجّل تاني من ضبط الحكاية.

## 202611300210 · 2026-11-30 · CR-2026-001
- Documentation baseline v1.0 added (`docs/`, `tools/`, `.github/`). No code change.

## 202611300210 · 2026-11-30 · CR-2026-002
- Docs v1.1: source map (live bundle vs 16-Nov source), Apps Script integration confirmed from source; RISK-01 raised to Critical, RISK-08 to High. IDs: RISK-01, RISK-08, FR-AUTH-06.

## 202611300210 · 2026-11-30 · CR-2026-003
- Source recovered from live app into `TAX_Lens_source_2026-11-30.zip` (owner PC); byte-identical rebuild verified. RISK-01 → High; runbook §2 updated.

## 202611300210 · 2026-11-30 · CR-2026-004
- Source now in private repo `taxlens-src` (verified byte-identical from a fresh clone). RISK-01 → Medium.

## 202611300450 · 2026-11-30 · CR-2026-005
- Activity log, presence, password-change requests and update e-mails restored (`logUrl`). Fix: publishing from user management no longer erases `logUrl`. IDs: RISK-08, NFR-SEC-08, FR-AUTH-06.

## 202611300450 · 2026-11-30 · CR-2026-006
- Security review of Google Maps key and GitHub tokens: both already minimal. RISK-04 → Low. Docs only.

## 202611300520 · 2026-11-30 · CR-2026-008
- Custom monitoring topics: admin «مواضيع الرصد» (add/pause/delete), a tab per topic, automatic YouTube + Google News search per topic. Supabase: new `monitor_topics` table + RLS, `plat` checks widened to `t_*`, `mon_can()` extended, `tl_mon_topic_delete` RPC; `monitor_ingest` updated (source now in `taxlens-src/backend/supabase`). IDs: FR-MON-05, FR-MON-04, ADR-0008.

## 202611300620 · 2026-11-30 · CR-2026-009
- Interactive maps: «3D حقيقي» view (WebGL, three.js r128 bundled for offline use) beside the current view, applied to the same metrics, timeline, filters, selection and analysis modes; overlay-only modes stay 2D. New file `web/imap3d.js`, hooks in `web/tl_imap.js`. IDs: FR-GEO-02, FR-GEO-01.

## 202611300700 · 2026-11-30 · CR-2026-010
- TAX Lens 2027 design (`tl_lux.js`), assignable per user (ui=lux). Unified platform header/toolbar, new home cards, motion system. No data or logic change. IDs: FR-UX-06, FR-UX-07, FR-UX-08, ADR-0009.

## 202611300720 · 2026-11-30 · CR-2026-010 (fix)
- 2027 design: home cards mapped to the real tile layout; KPI row adapts to 3 or 4 KPIs; reta daily report no longer duplicated in platform tools.

## 202611300730 · 2026-11-30 · CR-2026-011
- Fix: the «3D حقيقي» toggle now also shows in the full-screen map bar (where the maps open by default). Rebuilt on top of CR-2026-010 (2027 design) after a release race briefly replaced app 202611300720 with 202611300625. IDs: FR-GEO-02.

## 202611301120 · 2026-11-30 · CR-2026-012
- Pre-demo fixes from the full smoke test: monitoring page no longer shows the RETA side menu; foreign and channels subtitles show the registrants date separately from the transactions date (`geo.regD`, set by the registrants update); 3D map lighter (no preserved buffer, 1024 shadows, pixel ratio 1.5) and drops shadows automatically on slow devices. IDs: FR-GEO-02, FR-MON-01.

## 202611301345 · 2026-11-30 · CR-2026-013
- New «حكاية الرصد» (monitoring story): button on the monitoring page plays a 7-day narrated story (volume, mood, topics, top issues, sources, official-page comments, alerts, response status). Aggregates only, no names. New module `web/tl_monstory.js`; `tl_story.js` gains a `mon` branch. Story audio for this story is not pre-recorded yet. IDs: FR-MON-06.
- Data: re-recorded 42 stale narrated scenes (tsrf, reta, lead) in `story/*.json`.

## 202611301430 · 2026-11-30 · CR-2026-014
- Fix: weekly simplified-regime registration-number report wrote the text "null" for SAP rows without a registration number. Now falls back to another registration-number column, drops rows still missing one with a warning count, and leaves the days-difference cell blank when a date is missing.
- Monitoring story: excludes the unclassified issue «أخرى» from top issues; corrected single-alert wording. IDs: FR-MON-06.

## 202611302230 · 2026-11-30 · CR-2026-015
- 2027 design: unified 60-30-10 colour system (light surfaces, navy top bar only dark area, platform colour as stripe+dot only, semantic green/red/amber), all text contrast >= 7:1 for body. Fix: home cards replayed their entrance on every data refresh. IDs: FR-UX-07, ADR-0009, NFR-ACC-01.

## 202611302240 · 2026-11-30 · CR-2026-016
- Home weekly pill: colour now follows the figure it shows (tsrf collections, not disposals count; reta compares 6-day windows). All designs. IDs: FR-UX-09.
