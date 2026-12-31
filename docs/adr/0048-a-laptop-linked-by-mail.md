# ADR-0048: One place to link a device, and a laptop linked by mail like the tablets

- **Status:** Accepted
- **Date:** 2026-12-31
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0047 (amended: points 3 and 5, and its first rejected alternative), ADR-0045 (the square that is taken along; unchanged, used for the laptop too), ADR-0030, ADR-0031 (packages by mail, several devices on a mailbox), ADR-0034 (secrets locked by Windows), ADR-0037 (the tablets' programs in the signed package), RISK-52, RISK-54, RISK-55, CR-2026-476

## Context
Linking a laptop, a phone and a tablet took two places on the PC (the panel for the squares, `Laptop-Flash.cmd` for the flash) and a guide beside them. The laptop was not in the owner's list of devices, and he could not let go of it. He asked for one small program that links whatever he picks and does everything but the mailbox itself («الخطوة الوحيدة اللي هعمل هي اني هجهز ايميل Gmail»); for a person's three devices to be on one mailbox, shown as such, with a choice between letting go of one device or of the mailbox; and, asked whether the laptop goes on taking its updates from the internet: «لا نسخة اللاب توب تشتغل بالايميل بردة».

ADR-0047 had refused the tablets' way on a laptop, because a mailbox password on a Windows machine that is not the owner's is a risk. He was told, and it is accepted with two conditions: that password is on the laptop only under Windows' own lock, and the flash carries only the square, which opens nothing without the number.

## Decision
1. **«ربط جهاز»** (`laptop/link.js`, started by `Link-Device.cmd` or its icon): a page on `127.0.0.1` where the owner writes a name, one Gmail address and its app password once, ticks laptop, phone, tablet, and gets a number of six digits. It then makes a square for each and the flash for the laptop, rehearses the flash, walks through the steps of each device with a picture of its screen, and says when each has answered.
2. **It is a second face of the panel, not a second server.** It does everything through the panel's own doors (`control.js --open` for the way in, then `tablet-scan`, `tablet-unpair`, `sync`); it changes no program of the PC's server and keeps no secret. It remembers names only (`private\link-devices.json`): whose a mailbox is, and which device is a laptop, a phone or a tablet.
3. **The laptop is one more device of the tablets' kind.** The flash carries the square of ADR-0045 (`link` in its manifest). On the laptop the tablets' programs run unchanged (`boot.js`, `tablet-app.js`, `tablet-pack.js`…) in the process of `laptop.js`: the number once, the PC's list from the mailbox, a key of its own, and from then on the PC's packages by mail, with its answers. It is in the panel and in «الأجهزة المربوطة» like the others.
4. **What is on its disk.** `pair.json` and `mail.json` are written and read through `secret-lock.js` (Windows data protection, that user on that machine; `laptop/keep.js`). Where that does not work, the laptop is not linked: it says so and stays as ADR-0047 made it. The square is deleted when it is used or out of time.
5. **Linked, it asks no public address for updates by itself.** Not linked yet (no line to the mailbox, «بعدين», a wrong number), it opens and renews itself as in ADR-0047, and asks for the number at each opening while the square lives (seven days).
6. **A flash is for one laptop.** A copy that is linked already is not linked to another owner without a question on its screen.
7. **Letting go:** one device (`tablet-unpair`), or the mailbox: every device on it, after which the PC has no password of it, and the page says to delete the app password at Google. The copy on the device stays at its last state until it is taken off.
8. **The guide is the same page** without the part that does the work (`laptop/make-guide.js`), so that what the owner reads on his phone and what the program shows cannot differ.

**What does not change.** The platform, the vault, keys, users, permissions, the PC's server programs, the tablets and their app, the three ways of adding a tablet. A flash without a square works as before.

## Consequences
- A publish reaches the laptop by the owner's mailbox, also one that a data owner put on the PC and that is not on GitHub yet (ADR-0040), and he sees that it arrived.
- One mailbox password is on up to three devices. Losing any of them means: let go of it, make a new app password, and give it to the others («كلمة مرور الصندوق»).
- The laptop's network must let mail through (`imap.gmail.com:993`, `smtp.gmail.com:465`). Many offices do not: then a phone's hotspot for the minute of the linking, and updates arrive when it is on such a line.
- The programs that came with the flash are replaced by the signed ones that travel in the packages, as on the tablets (ADR-0037); `laptop.js`, `page.js` and `keep.js` still change only with a new flash.
- `keep.js` stands between the tablets' programs and the disk. It should go into those programs at their next change (roadmap 17).

## Alternatives considered
- **The laptop takes its updates from the public address (ADR-0047).** Simpler and without a secret; not what the owner wants. It stays as the way that works while the laptop is not linked.
- **The mailbox password on the flash.** No number to type; whoever finds the flash has the mailbox. Rejected.
- **A page in the control panel.** The right home, but it means a new release of the PC's server programs; a program beside them could be tried without touching what works. Next (roadmap 17).
- **The mailbox password under a key that the owner types at each opening.** Safer on a shared Windows account; a password more, each time, for someone who has one already. Rejected.
