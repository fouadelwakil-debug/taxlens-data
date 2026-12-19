# Operations Runbook

## 1. Weekly data update (admin)

1. Put the new source exports in the admin's **Data Source** folder: `tasrofat.xlsx`, `retr.xlsx`, appointments export, simp weekly xlsx, RETA pptx, payroll PDF.
2. Open TAX Lens in **Chrome or Edge** and sign in as admin. Open **Admin → data update centre**. Grant the folder the first time; the permission is remembered.
3. Pick the platform(s). The centre parses, aggregates, encrypts and publishes. Wait for the verify step to confirm.
4. Open each updated platform and check that headline totals match the source (FR-DATA-*).
5. A `data` notice is created and the e-mail notification is sent automatically (once per platform per 10 min).

**If figures look wrong:** do not publish again on top. Restore the previous `vault.json` from Git history (§4), fix, then publish.

## 1a. Data owners and the Data Centre (ADR-0040, CR-2026-424)
- **Give the role:** admin screen → «أعدّل مستخدم أو صلاحية» → the user → «📥 مسؤول بيانات (مركز البيانات) لـ» → tick the platforms → «تطبيق» → «نشر التغييرات». Leave the platform itself unticked above if the user should see the Data Centre only. The old «رفع وتحديث البيانات» switch gives the GitHub token and the vault key: take it off users who only update.
- **Where they work:** the internal server's address (office network or the Tailscale address), signed in with their own account. From the GitHub portal the Data Centre shows the state but does not publish, unless the admin ticked «يحدّث من النسخة الأونلاين كمان» for that user (CR-2026-425): then they publish from the portal or the server alike and the update reaches both. That switch puts the GitHub token in their bundle (not the vault key): give it only where needed.
- **After a new GitHub token (§6):** publish users once so data owners with the online switch receive it.
- **An update:** «مركز البيانات» → «حدّث البيانات» → the device's folder or dropped files → the guard's «قبل وبعد» → «انشر التحديث». A stop (⛔) means the file looks wrong: fix the file; only an admin can publish past a stop.
- **Going back:** the platform's card → «رجّع نسخة سابقة» → the copy → press twice. The server keeps the previous copy of each data file in `backups/`.
- **Admins:** once data owners are in use, publish from the internal server, not from the GitHub portal, so a publish builds on the data owners' figures. Any admin publish from the server also carries those figures to GitHub.
- **Remove a data owner:** untick the platforms (or disable the user) and publish users. Their key leaves the vault and devices refuse their files; the figures fall back to the vault's box, so publish an update or return to a good copy if needed.
- **Checks:** `tools/test_dfile.js`, `tools/test_dfile_server.js`, `tools/test_dguard.js`, `server/test_dataowner.js`, `server/test_datacenter.py`, `server/test_dc_admin.py`, `server/test_dc_online.py` (all in `tools/run_all_tests.sh`).

## 2. Releasing a new app version

Automatic since 2026-12-11 (ADR-0020). Works the same from a phone or a computer; nothing to sign by hand.

0. Work only in the private source repo `fouadelwakil-debug/taxlens-src`. Before any edit, run `tools/verify_build.sh <published app.html>` and confirm it prints `IDENTICAL`.
1. Change the source, bump `var MY='YYYYMMDDHHmm'` in `web/tl_version.js` (later than the published version), build and test locally.
2. Push to `main` of `taxlens-src` (put `[urgent]` in the commit message to publish with `force:true`). The `release` workflow builds `app.html` with the same inputs as `verify_build.sh`, syntax-checks it, walks every platform of a test build in Chromium, then opens the admin screen and the studio through their own buttons (`tools/ci_test.sh`; a button it cannot find fails the release, CR-2026-416; any page error or CSP block stops the release, CR-2026-341), runs `check_docs.py` against it, signs `app.html` and `app-v2.html` with the CI key, verifies the signatures against the portal's `PUBKEYS`, commits app + `.sig` + `lib/` to `taxlens-data`, then commits `version.json` pinned to that commit.
3. Check that the two commits by "TAX Lens release" appeared in `taxlens-data`. If they did not, open the Actions tab of `taxlens-src` (`release` run) for the reason.
4. Then commit the docs (requirements, `check_docs.py --generate`, CHANGELOG with the CR) to `taxlens-data` and confirm the docs-check passed.
5. When a change adds or changes a library (a new file name under `lib/`), copy the file from the build (or from `taxlens-data/lib/` after the release) to `lib/` of `etax-taxlens/etax-taxlens.github.io` in the same change; the release stops with «is not on the portal» until it is there (CR-2026-367, ADR-0026).
6. Never commit `app.html`, `app-v2.html`, their `.sig` files or `version.json` by hand while the workflow works; the manual path in §5a is for emergencies only.

## 3. User administration

| Task | Steps |
|---|---|
| Vault signing key (once, after CR-2026-342) | Admin → users: the bar says «تحديث أمان بانتظار النشر» → press **نشر التغييرات**. Every bundle gets the public key, publishers get the private key |
| Rename or remove a group | Admin → users → groups: edit the name and press «غيّر الاسم», or «احذف المجموعة» (only when it has no members; the group with code `admin` gives platform administration and cannot be deleted), then «نشر التغييرات». Moving a user to another group resets their platforms and flags to that group's defaults, and only the `admin` group gives «إدارة المنصة»: check the user's boxes before «تطبيق ونشر» (CR-2026-359) |
| Add user | Admin → users → add; set group, platforms, screens, features; publish; give the password through a separate channel |
| Disable user | Toggle disabled → publish. Their session ends ≤ 2 min. If they held platform keys that must stay secret, rotate keys (§5) |
| Reset password | Set a new password → publish. Or approve the user's encrypted change request in the users screen |
| Grant monitoring | Add `grant_mon_<platform>` |
| Give one user the Stories Studio | Users screen → edit the user → tick «استديو الحكايات» under permissions → apply → publish (adds `grant_studio`). Whole groups are enabled from the story settings instead |

## 4. Rollback

| What | How |
|---|---|
| App | `git checkout <prev> -- app.html app-v2.html`, bump `version.json` with `force:true`. The older app must keep its own `.sig` (restore `app.html.sig` and `app-v2.html.sig` from the same commit); an unsigned copy is refused by the portal (CR-2026-365 removed `backup/`) |
| Data | Prefer **Admin → history → رجوع** (it re-signs). By hand: `git checkout <prev> -- vault.json` (and affected sidecar folders), commit, push, **then publish once from the admin screen** (any change, e.g. a notice) and confirm the security prompt: devices refuse an older or unsigned vault until it is re-signed with a newer `seq` (ADR-0023) |
| Portal | Revert commit in `etax-taxlens.github.io`; bump `CACHE` name in `sw.js` |
| Chat and monitoring database | Admin → «المنصة» → «نسخة احتياطية للمحادثات» → «استرجع من نسخة» with the latest `.tlbak` (it adds missing rows only). After a total loss, publish users first so the chat accounts exist again, then restore. If Supabase paused the project, restore it from the Supabase dashboard; no data is lost (CR-2026-366) |

## 5. Platform key rotation

**When:** after removing anyone who held a platform key, after any suspected leak, and at least once a year for every platform.

From CR-2026-344 (ADR-0024) this is one click: **Admin → «تدوير مفاتيح المنصات» → «دوّر المفتاح»** next to the platform. It works from any device; keep the page open for the few minutes it takes.

1. The tool saves the new key first, then moves the platform's side files (story audio; for Facilitation also `simpr/`, `simpr20/`, `simpx/`, `simpp/`) to the new key and checks each one, then publishes the vault with the new key, new bundles and the date.
2. Users of that platform and the other admins sign in again within two minutes.
3. If the message says some story scenes need narration again, regenerate them from «ضبط الحكاية».
4. If it stops halfway, the button turns into «كمّل التدوير»; press it and it continues with the same key.

Data already published under the old key stays readable in Git history to anyone who kept that key (accepted, RISK-10). The old key is kept only in the admins' box so «رجوع» to an older version still works. The table in the card shows the last rotation and when the next is due; the record below is kept for reference.

### 5.1 Rotation record

| Platform | Last rotation | Next due |
|---|---|---|
| tsrf | not recorded | by 2027-12-10 |
| simp | not recorded | by 2027-12-10 |
| reta | not recorded | by 2027-12-10 |
| pay | not recorded | by 2027-12-10 |
| admin key | not recorded | by 2027-12-10 |

## 5a. Signing keys (ADR-0017, ADR-0020)

- **CI key (normal path).** Made once by `Documents\TaxLens-Signing\3-setup-auto-sign.cmd` on the owner's computer and stored only as the encrypted secret `TL_SIGN_KEY` of the `release` environment of `taxlens-src` (main only), next to `TL_DATA_DEPLOY_KEY` (deploy key, write access to `taxlens-data` only). Its public key is in the portal's `PUBKEYS`. To revoke: delete the secret and the deploy key, remove the public key from `PUBKEYS`, and release with the owner's key until a new CI key is made by running the setup again.
- **Owner's key (backup):** as below.

- **In place since 2026-12-11.** The private key is in `%USERPROFILE%\TaxLens-Key` on the owner's Windows computer; the signing kit is `Documents\TaxLens-Signing` (`sign_app.js`, `1-make-key.cmd`, `2-sign-app.cmd`). To sign a release: put the new `app.html` and `app-v2.html` in that folder, double-click `2-sign-app.cmd`, then commit the two `.sig` files it writes.

- **Create once** on the owner's computer, inside `taxlens-src`: `node tools/sign_app.js keygen <path outside any repository>/taxlens-signing.jwk`. Keep a copy in the password manager. Copy the printed public key into `PUBKEY` in the portal's `index.html` and publish the portal.
- **Every release:** after committing `app.html` and `app-v2.html`, run `node tools/sign_app.js sign <key file> app.html app-v2.html` in `taxlens-data`, check with `node <taxlens-src>/tools/sign_app.js verify '<public key>' app.html app-v2.html`, commit the two `.sig` files, then commit `version.json`.
- **Key lost:** generate a new key, update `PUBKEY` in the portal, sign the current release.
- **Key leaked:** the same, then review every release signed since the leak.

## 6. Incident: suspected token or password leak

1. Revoke the GitHub token immediately (GitHub → Settings → Developer settings).
2. Check recent commits on `taxlens-data` and `etax-taxlens.github.io` for unknown changes; revert.
3. Reset affected passwords; rotate platform keys (§5); issue a new token to admins.
4. Rotate ElevenLabs, Supabase service and Maps keys if their bundles were exposed.
5. If the signing key may be exposed, follow §5a (key leaked).
6. Record the incident and a postmortem in `docs/incidents/`.

## 7. Monitoring the system

| Check | Frequency |
|---|---|
| Data freshness alert on home screen | Daily |
| GitHub commits list (only expected publishes) | Weekly |
| `check_docs.py` | Every release |
| «فحص شامل» in the server control panel (CR-2026-418): every line green, or press what each line says | Weekly, and after any trouble |
| `tools/run_all_tests.sh` in `taxlens-src` (CR-2026-417): every local test on made-up files, with a summary; `--quick` leaves out the platform walk | Before a release that touches the server, the tablet app or the drive |
| Bundle size (< 5.5 MB alert) | Every release |

## Transactions weekly source (CR-2026-386)

Folder `Data Source\RTA\تحليل بيانات التسجيل` on the admin PC. From 13 December 2026 the source is two SAP exports: `ZREG_ADD-YYYY-MM-DD-HH-MM.xlsx` (registrants) and `ZINNCOME-YYYY-MM-DD-HH-MM.xlsx` (disposals). The update centre takes the newest of each; the earlier Arabic reports still work. The exports carry no tax due, transaction value, passport or national ID, so the analyses that need them are not drawn until the source carries them again. When a source changes shape: run `Documents\TaxLens\tools\1-structure-report.cmd` (source `tools/xlsx-structure` in taxlens-src); it writes `structure-report.txt` with sheet names, titles, counts and masked patterns only, so the shape can be read without the raw file leaving the PC.

## Internal server (ADR-0027, CR-2026-375)

On the owner's PC in `Documents\TaxLens\` (outside OneDrive). Instructions in Arabic: `server\README-AR.txt`.

- First time: `server\1-install.cmd` (folders, first copy from GitHub, start at every sign-in, opens `http://127.0.0.1:8787/`).
- Start / stop: `2-start.cmd`, `4-stop.cmd`. Logs: `logs\server.log`, `logs\access-YYYY-MM-DD.log` (no contents).
- Level with GitHub: automatic every 15 minutes; by hand `3-sync.cmd`. The vault is never stepped back.
- Sign-in gate: switches on by itself once the vault holds `access.gate` (the admin's one-time «تحديث أمان» users publish after CR-2026-375). Until then the server answers nothing to the internet.
- A release without GitHub: put the signed files in `incoming\`, run `5-activate.cmd` (refuses anything unsigned or changed).
- Internet: Tailscale installed and signed in, Funnel allowed in the Tailscale admin console, then `6-funnel.cmd` as administrator; `7-funnel-off.cmd` closes it.
- Install as an app (CR-2026-380): the server's sign-in screen invites phone users to add TAX Lens to the home screen (`server\tl-install.js`), so they open it from an icon and not from the long address. `6-funnel.cmd` may be run again at any time: it resets Funnel and reopens it.
- Backups: every replaced file under `backups\<time>\`, a daily copy `backups\daily-YYYY-MM-DD` kept 7 days.
- **Control panel (ADR-0028, CR-2026-379):** once, `server\8-control-install.cmd` (desktop icon «TAX Lens Control», no administrator rights). Then the icon opens `http://127.0.0.1:8788/` with a one-time ticket: state, start / stop / restart, sync now, activate, backup now, Funnel on / off (Windows asks yes/no), emergency lock, today's activity. It runs beside the server, not instead of it: every `.cmd` file above still works. Its record: `logs\control-YYYY-MM-DD.log`; its output: `logs\control.log`. Opened without the icon it shows a locked page and runs nothing. Since CR-2026-393 the page also shows the path (published version, server, internet address, tablets), count-downs to the next automatic sync, tablet round and daily copy, each running order with its start time and an estimate, the tablets as cards (lit = answered the last package, not "switched on now") and a live record to the second; the count-downs need `logs\server-started.json`, which the server writes when it starts, so they appear after the first restart with the new `taxlens-server.js`. Test: `python3 server/test_control.py`.
- **Tablet app (ADR-0030, CR-2026-388):** install `TaxLens.apk` on the tablet (Android asks to allow installs from the file manager or Quick Share). First run unpacks the copy (a minute or two). Pairing, once: control panel → التابلت → mailbox + app password → «اربط التابلت»; copy `tablet-out\TaxLens-Pair.tlpair` to the tablet by cable or Quick Share; in the app (long press on its icon → «الربط والتحديث») «اربط بملف الربط» and type the code shown on the PC. From then on the PC sends what changed every 5 minutes and shows the tablet's answer; «ابعت تحديث المنصة» adds the platform's own files; «جهّز ملف للكابل» writes the package to `tablet-out` for «طبّق ملف تحديث» in the app. Lost tablet: «افصل التابلت» in the panel and revoke the app password in the Google account. Building a new APK: `server/android-app/build.sh` with the signing key from `Documents\TaxLens-Signing\android\` (never in the repository).
- **Tablet programs in the package (ADR-0037, CR-2026-419):** once, install the app file of CR-2026-419 on each tablet over the earlier one (the pairing stays). After that a change to the tablet's programs needs no app file: push it to `main` of `taxlens-src`; the `tablet-code` workflow publishes the signed list `tablet-code.json`; copy the new server files to the PC (the PC sends programs only when its server folder is the published list; «فحص شامل» says when it is not); each tablet takes them with its next package and runs them from the next start of the app. The tablet's card shows «برامجه: <version>». A set that stops early three times is dropped by the tablet itself and the earlier programs run; the tablet log says `BOOT`. Changes to `server/boot.js` still need a new app file.
- **Pairing over the office network (ADR-0038, CR-2026-422):** with the PC and the tablet on the office Wi-Fi: on the PC «التابلتات» → «ربط تابلت جديد» (or «كود ربط جديد»); the code box says the window is open and until when, with the PC's address. On the tablet: «الربط والتحديث» → «اربط من شبكة المكتب (بالكود بس)», type the code (leave the address empty). The window closes by itself once the tablet is paired, after ten minutes, or with «اقفل النافذة». The first time, Windows asks whether Node.js may use the network: allow it for private networks. If the tablet says it did not find the PC, type the address shown on the panel; if that fails too, the office network keeps devices apart: use the pairing file as before. `"lanPair": false` in `server\config.json` turns the window off.
- **«وصل لفين؟» (CR-2026-420):** after any publish the panel's first page shows where the newest data number and release have arrived: GitHub, this PC and each tablet (✓ arrived, ⏳ not yet or sent and waiting for its answer, ✕ sending failed), and «ابعت للتابلتات دلوقتي» for those still waiting. It stays until all have it, then six hours as «وصل كله».
- **The drive fixes itself (CR-2026-421):** when the drive is plugged into the PC while both say they hold the work, the panel asks once «الهارد محتاج يتصلّح»; «صلّحه دلوقتي» keeps the work on the PC and first brings any newer published data and new source files from the drive (nothing deleted). «بعدين» leaves «صلّح الهارد» on the page.
- **Server programs with one press (ADR-0039, CR-2026-423):** once per PC: «التحديثات» → «فعّل التحديث بزرار»; the panel writes `server\update-key.pub.json` (a public key). Add its content to `server/update-keys.json` in `taxlens-src` and push; the `server-code` workflow then publishes a bundle locked to that PC. From then on, after any change to `server/`, the panel's first page shows «فيه تحديث لبرامج السيرفر» and «حدّث السيرفر»: press it, wait a few seconds, then open the panel again from its icon. If the new panel does not answer within 90 seconds the programs of before come back by themselves; by hand: `node server\server-update.js rollback`. The programs of before are in `backups\server-<time>\`.
- **Several tablets (ADR-0031, CR-2026-389):** in the control panel, «التابلتات» lists each paired tablet with its name, mailbox and last answer; «أضف تابلت» pairs another (name, its own mailbox, its app password) and shows that tablet's one-time code; each card has its own «ابعت دلوقتي», package to `tablet-out\<id8>` for the cable, and «افصل». A lost tablet: «افصل» on its card only, then revoke its app password in that Google account. A mailbox on another provider: add its servers under `tabletMailByDomain` in `server\config.json`. Fingerprint in the app needs Android 9 or later and a fingerprint or screen lock set on the tablet; downloads from the app go to `Downloads/TaxLens`. Users and permissions follow the vault: after publishing users, a tablet takes them in its next package (PC round every 5 minutes, app every 10 while open).
- **The pairing code was lost (CR-2026-415):** if the code screen was closed before the code was typed into the tablet, do not unpair. On that tablet's card in «التابلتات» press «كود ربط جديد» and confirm: a new pairing file is written to the tablet's folder («افتح الفولدر») and a new code is shown. Move the file to the tablet and type the code as usual; keep the code screen open until the tablet says it is paired. The button shows only for a tablet that has never answered. When the PC says «الشغل دلوقتي على الهارد» it pairs no tablet: bring the work back first.
- **Updates in the control panel (CR-2026-405):** «التحديثات» lists the published changes in Arabic from `updates.json`; add a line at the top of that file with every change (version for a platform release, empty otherwise). Each tablet card shows how many platform releases it is behind and, under «اللي اتبعتله», each package with what became of it. An alert «الكمبيوتر مش عارف يبعتله» means the PC cannot reach the mail service: check the PC's internet or VPN, or use «جهّز ملف للكابل».
- **The control panel's pages and scene (CR-2026-408):** the panel opens on «نظرة عامة»: a live 3D scene of the server, each paired tablet, the published release, the internet address and the portable drive, with a health strip above it. Clicking a name in the scene shows its details (the server's restart, stop and start are there); each section is a page of its own in the side menu, and a page can be opened by its name after `#` (`#tablet`, `#pv`, `#updates`, `#net`, `#backup`, `#boot`, `#log`). Two switches at the top: light or dark, and Arabic or English (changing the language reloads the page; the published updates' titles and the tablets' names stay as written). On a computer with no WebGL the scene is a plain list; on a slow one it drops its reflection and glow, then becomes a still picture, so orders are never held up. Files to keep beside `control.html`: `ctl-three.min.js`, `ctl-cairo-arabic.woff2`, `ctl-cairo-latin.woff2`. After copying new panel files, close the panel and open it from its icon.
- **Mailbox clearing and alerts (CR-2026-397):** after a tablet answers, the PC moves that package and the answers up to it out of the tablet's mailbox (to the Trash where the server has one; Gmail empties it after 30 days). Only subjects `TAXLENS PKG|ACK <this tablet's id> <number>` up to the answered number are touched. `"tabletMailClean": false` in `config.json` turns it off. A tablet card shows an alert when something was sent and no answer has come for `tabletQuietHours` hours (24 by default), and when an answer in its mailbox did not open with its key (shown for a week). If refused answers repeat, revoke that mailbox's app password in the Google account and pair the tablet again. The panel must be restarted once after these server files are replaced.
- **Secrets locked on the PC (ADR-0034, CR-2026-402):** each tablet's `pair.json` and `mail.json` are kept locked by Windows data protection for the Windows account that runs the server. Old plain files are locked by themselves the first time they are read, and a `LOCK … locked (was plain)` line goes into `logs\tablet-YYYY-MM.log`. To check the lock on the PC: `node server\secret-lock.js --check` must print `"ok":true`. The control panel shows a line under «التابلتات», and an alert on a tablet whose files do not open. **Keep the same Windows account and change its password only from inside it.** If the account is deleted, or its password is reset by someone else, the locked files no longer open: «افصل» each tablet, make a new app password in its Google account, and pair it again. Do not copy `private\` to another PC to move the server; pair the tablets again there. If a card says Windows protection does not open «دلوقتي», do **not** unpair (that deletes the pairing): close and reopen the panel, then run the check; if `--check` reports a language-mode or `Add-Type` error, the PC's PowerShell is restricted by policy (AppLocker or WDAC) and the lock cannot work there. If the app passwords may have been copied while still plain (a backup or synced folder of `private\`), make a new app password for each mailbox and pair again. Turning on BitLocker or Device Encryption in Windows settings protects the disk as a whole.
- **The portable drive, the simple way (ADR-0036, CR-2026-413):** the page «الهارد المحمول» shows one line, «الشغل دلوقتي على: جهازك» or «على: الهارد», and one button. **Before leaving:** plug the drive in, unlock it with the BitLocker password, press «خد الشغل على الهارد» and confirm: the drive's copy is brought up to date with the source files, the work moves to it, and it is unplugged. The drive's secrets password is asked for only the first time (and once more on a drive prepared before this change). **Away:** «Start TAX Lens» on the drive, then «Stop TAX Lens». **Back:** plug the drive into the PC, unlock it, open the panel: the first page says the work is on the drive; press «رجّع الشغل للجهاز» and confirm. While the work is on the drive, the PC does not send to the tablets, and its first page says so. If the panel says the drive still thinks the work is on it: «صلّح الهارد». Everything in the lines below is still there under «متقدم: كل خطوة بإيدك».
- **«السيرفر واقف» while the platform works (CR-2026-414):** seen on the first real run from the drive on another computer. The panel gave the server's status call 1.5 s and called anything slower «واقف». It now gives 2.5 s, and a server it has already heard from counts as up while something still listens on its port; the health strip then says «شغال، بيرد ببطء». The platform page (`http://127.0.0.1:8787`) is the plain check: if it opens, the server is up. The panel also no longer looks for drives every time its tab comes back: at most once a minute, and not at all from a drive away from its PC.
- **The server on an encrypted drive (ADR-0035, CR-2026-406):** (1) In Windows, right-click the drive in This PC → Turn on BitLocker; print the recovery key and keep it away from the drive; leave «unlock automatically on this PC» off. (2) Control panel → «الهارد المحمول» → «دوّر على الهاردات» → «جهّز», and type the drive password twice (12 characters or more, not the BitLocker one). The drive gets `TaxLens\` and, at its top, «Start TAX Lens» and «Stop TAX Lens». (3) To work from it: «خلّي الهارد ده الشغال» while it is plugged into the PC. (4) On another of your Windows machines: unlock the drive, run «Start TAX Lens», type the drive password; when done, «Stop TAX Lens» (it ejects the drive). (5) Back to the PC: plug the drive into the PC and press «خلّي الجهاز الأساسي الشغال» (or «خلّي النسخة دي الشغالة» from the PC's panel). Only the active copy sends to the tablets; a standby copy refuses to pair or unpair. «حدّث النسخة» refreshes a standby drive from the PC. The drive's logs stay on the drive. **Active drive lost or broken:** on the PC's panel, «النسخة الشغالة ضاعت: اشتغل من دي» (the tablets' numbers jump ahead so they accept it); prepare the old drive afresh before using it again. Raw files go to the drive only if `"rawSource"` in `server\config.json` names their folder and the box is ticked.
- **Raw source files on the drive (CR-2026-409):** the option «انسخ كمان ملفات المصدر» in «جهّز» / «حدّث النسخة» appears when `rawSource` in `server\config.json` on the PC is the full path of the source-files folder and that folder is there (on the owner's PC: `TAX_Lens\local\Data Source`). The panel reads the setting each time «دوّر على الهاردات» is pressed, so it does not have to be started again. The files go to `TaxLens\raw\` on the drive, about 1 GB at the time of writing, so the copy takes some minutes; files that OneDrive keeps online only have to be downloaded by Windows first, which needs the internet (not tried). Later runs of «حدّث النسخة» with the option ticked copy only what is new or changed; nothing is removed from the drive.
- **Updating data while working from the drive (CR-2026-411):** «Start TAX Lens» opens the control panel and the platform. Sign in as admin, update the data from the new source files and publish as usual; this needs the internet on that computer, because publishing goes to GitHub and is copied to the drive's server, and it works whether the drive is the active copy or a standby one. Keep the new source files in `TaxLens\raw\Data Source\` on the drive. Back at the PC: if the drive was the active copy, «خلّي النسخة دي الشغالة» brings what was published and the new source files to the PC at once, and what it replaced on the PC is under `backups\handover-<time>`. If the drive stayed a standby copy, the PC gets what was published at its next automatic sync, and new source files on the drive are copied to the PC by hand. The control panel has «افتح المنصة» at the top on every copy.
- **Two copies both say active (CR-2026-412):** this happens when «النسخة الشغالة ضاعت: اشتغل من دي» was pressed on the PC while the drive was only unplugged, not lost. Do not start the drive. Plug it into the PC, unlock it, open «الهارد المحمول» → «دوّر على الهاردات»: the alert shows, and the drive's row has «خلّي الهارد ده احتياطي». Press it and confirm, then «حدّث النسخة». From now on the panel refuses that take-over while the active drive is plugged in and open, and says to use «خلّي النسخة دي الشغالة».

