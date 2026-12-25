# ADR-0044: Adding a tablet by one scan, and an app that takes what waits before it opens

- **Status:** Accepted · beside it, since CR-2026-465, a third way for a tablet on another network (ADR-0045); the form of this one also takes a new mailbox, so point 6 no longer needs one that is registered
- **Date:** 2026-12-24
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0030 (tablet app and packages by mail), ADR-0031 (several tablets), ADR-0034 (secrets at rest), ADR-0037 (tablet programs), ADR-0038 (pairing with the code over the office network), ADR-0039 (server programs), RISK-40, RISK-45, RISK-51, CR-2026-464

## Context
Adding a tablet took a new Gmail account with 2-step verification and an app password, a file with the app carried to the tablet, and a code typed on it. The owner asked for something «بسيطة وسهله ومباشرة علي طول», with the tablet linked to **his own copy on his PC**, not to the online edition. He also opens a tablet in front of the minister after days away, and the update it had missed took long and started behind an open platform.

ADR-0038 rejected a QR code because the app would have needed a code-reading library and the camera. Here the tablet's own camera app reads the code and opens a web page, so the app needs neither.

He approved this on 24 December as a **second way**: «ونحافظ علي الطريقه القديمه زي ما هي».

## Decision
1. **One scan.** The panel shows a QR code: `http://<the PC>:8797/<id>#<S>`. S is 32 random bytes, for one tablet, once. A browser never sends what follows `#`, so S does not cross the network; `<id>` is made from S and says nothing about it.
2. **The page gives the app its PC.** The page (from the PC, no outside address) fetches the app file and adds a small ticket (S and the PC's addresses) to it **in the tablet's browser**, in the APK Signing Block under an ID of ours. Android checks the signatures it knows and passes over other IDs, so the file's signature stays good. After the installation the app reads the ticket from its own file. If the app is already there, the page hands it the ticket by a link (`taxlens://pair/…`); an app that is not paired asks its owner before it follows a link.
3. **Sealed talk.** The app and the PC speak in boxes locked with AES-256-GCM under keys made from S (HKDF), one key for each direction, each answer bound to its question; a box is taken once. Whoever does not hold S gets the page, the app file, or nothing.
4. **The pairing is the one of ADR-0030:** its own random key for each tablet. It is written on the PC only when the app has proved that it holds it, so a tablet that stopped earlier leaves nothing behind. A tablet that is already paired with this PC proves it with its own key, the PC proves the same back, and **its pairing stays**; a window opened from a tablet's card serves that tablet only; a tablet paired with another PC asks its owner first.
5. **The whole copy at once, from the PC.** The same files as a package, each checked against the list; put in place at the end under a package's rules (the vault with a good signature and not older, data first, then the vault, then the version). A copy that is cut goes on from the files it has. While the PC is pulling something new, or something is published meanwhile, the tablet waits a moment, asks for the list again and takes only what differs. When the window closes before the end, the mail brings the rest.
6. **After that, mail, as before.** The numbering goes on, and updates mailed before the copy are passed over. The mail path is tried at once, while the tablet is still in the office. **A new tablet uses a mailbox that is already registered**, so no Google step is needed: subjects carry the tablet's id, every package opens with one tablet's key only.
7. **One password change for all.** «كلمة مرور الصندوق» on a tablet's card takes the mailbox's new app password once; every tablet on that mailbox receives it inside its next sealed package, tries it, keeps it and says so. The panel says when all of them have it, so the old one can be deleted at Google. In a mailbox that several tablets share, our own cleared messages leave the trash after a day.
8. **The app opens on its own page.** It looks at the mailbox at once, takes the update that waits, with its progress, then opens the platform. It opens anyway when it does not know within five seconds, when nothing came in for fifteen, or when «افتح دلوقتي» is pressed; a line that dropped is tried again behind it (after 20 seconds, a minute, three minutes). Coming back after ten minutes does the same, only if an update is waiting. While this page is there the screen stays on, for a quarter of an hour at the most.
9. **The window** is on the PC's private addresses only (10/8, 172.16/12, 192.168/16), port 8797 (8798, 8799 if taken), one at a time, ten minutes without use, thirty at most before the pairing, sixty with the copy; twenty wrong asks and an address gets no more answers. Each step is in the panel's log with its address, never the secret. `"scanPair": false` in `config.json` switches it off. A standby copy (ADR-0035) refuses.
10. **The app file on the PC.** It holds programs and no copy, and is signed with the app's own key, on the owner's PC. It is published locked (`tablet-app.bin`, as in ADR-0039); which file it is, with its SHA-256, is in `server/tablet-app.json`, inside the signed server programs. The panel fetches it once, when it is first needed, and hands over nothing that is not that file.

**What does not change.** The old button, form, code, file and window (ADR-0030, ADR-0038) and the packages of tablets paired that way. (CR-2026-466: with the app file of point 10, which holds no copy, such a tablet needs the platform itself too. Its answer names no release, and the PC then sends the platform with the data by itself; until then it went only after «ابعت تحديث المنصة». This also completes point 5: the mail brings all of the rest.) The new page and the new app file are used only by a tablet that scanned. No program was added to the list that travels to the tablets (ADR-0037): an app file refuses a package that names a program it does not know.

## Consequences
- Adding a tablet: a name on the PC, one scan, Android's own questions, open. No Gmail, code or file.
- The minister's tablet needs one scan in the office to get the new app file. Until then it works as today.
- On the office network, for ten minutes, the page and the app file travel over plain HTTP. A device that can change traffic on that network at that moment could read S from the page or replace the app file on a **new** tablet (RISK-51). On a tablet that has the app, Android refuses a file with another signature.
- Tablets that share a mailbox share its password: a lost one is answered by unpairing it and changing that password once.
- Android's questions before installing a file from outside the Play store remain, and a Samsung tablet refuses such a file until «أداة الحظر التلقائي» (Auto Blocker) is switched off for the installation; the page says how. Google has announced that from 2027 such apps need a registered developer.

## Alternatives considered
- **The PC writes the ticket into the file.** Simpler, but S would cross the network in the clear. Rejected.
- **A press on the page after installing (the link alone).** One more step, easily missed; kept as the second path.
- **Numbers to compare on both screens.** No secret in the code, but one more thing to do. Rejected.
- **HTTPS with the PC's own certificate (ADR-0041).** The browser stops with a full-page warning before the first step. Rejected.
- **Updates over the office network after the pairing.** The tablets live elsewhere; one path is enough. Rejected again (ADR-0038).
- **The online edition on the tablet.** Declined by the owner: the tablet is linked to his copy.
