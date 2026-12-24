# ADR-0045: A tablet linked from any network, with a square its owner takes along and a number he chose

- **Status:** Accepted
- **Date:** 2026-12-24
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0017 (signed releases, the portal as the root of trust), ADR-0026 (portal), ADR-0030 (tablet app and packages by mail), ADR-0034 (secrets at rest), ADR-0037 (tablet programs), ADR-0038, ADR-0044 (the two ways before), RISK-40, RISK-51, RISK-52, CR-2026-465

## Context
Both ways of adding a tablet end on the network his PC is on, or with a file and a code carried by hand. The owner's tablets are elsewhere: «هو انت ليه عاوز اكون علي شبكة المكتب ضروري». He asked for linking from any network, and at once saw the question behind it: «هو انا هقدر افتح صفحة السيرفر من اي نت عادي». He will not: the panel answers on his PC only. He asked for this as a **third way** («هنعمل دة طريقة تالته»), and that a brand-new mailbox can be used when a tablet is added by scanning.

The tablet still has to follow **his copy on his PC**, not the online edition, and the PC may be asleep when the tablet is linked.

## Decision
1. **A square that goes along.** Before he leaves, the panel makes a square for one tablet, good for seven days. It is a link: `https://etax-taxlens.github.io/t/#…`. He photographs it, or sends the link. He also types a secret **number of six digits of his own choice**; it is in neither the square nor any record. At the tablet: scan, get the app, open it, type the number. A tablet that is linked already gets the new app file with the same square and no number; what it missed waits in its mailbox as before (ADR-0044).
2. **A photograph of the square says nothing about the number.** From the number, the tablet's id and random bytes of the link come (scrypt, HKDF) the first pairing key and a pad that hides the mailbox's app password. The password is sixteen letters, a number below 26^16, and the pad is added modulo 26^16, so **every** number gives sixteen letters. Only the mailbox can say whether a guess is right. The app allows five tries, then ten minutes. Only a Gmail-style app password can be hidden so; the panel refuses another.
3. **The page is on the portal's address.** The portal's repository is the root of trust: the token that publishes data cannot write there (ADR-0017), and a page that hands out an app must not be changeable by that token. The page names the app files it may hand over, by commit, size and SHA-256 (the present one and the three before it). A link chooses among them and brings the key that opens the locked file; it cannot bring another file. (A commit named by a link would prove nothing: GitHub serves the commits of forks under the parent's address.) The page allows itself no other address than GitHub's raw files. An app that is on the tablet already is opened by a link of its own (`taxlens://net/`), which app files from before do not answer to, so the browser goes on to offer the new one.
4. **The PC's list, the public files.** Before the square is shown, the PC mails its list (paths and SHA-256) under the first key, and renews it when its copy changes. The tablet takes the listed files from the public address, at the commit the PC's copy came from (GitHub, then jsDelivr), and checks each against the list. What the PC has and the public address does not travels inside the package. So the tablet ends with exactly the PC's copy, in a minute or two, also while the PC is off, and asks GitHub's API nothing. What cannot be had there comes by mail as always. The platform can be opened when the part it needs (about 20 of 184 MB) is in place.
5. **A key of its own, at once.** The link and the number may end in one chat, so the square's key is short-lived. With its first answer the tablet sends one half of a key agreement (X25519) and a mark of the device; the PC ties the square to that device and sends its own half in its next package; the tablet moves to the new key and answers under it; the PC forgets the first. From then on the link and the number open no package and make none. The same device installed again before that starts over; another device is refused and both the tablet and the panel say so.
6. **The PC learns of the tablet from the mailbox**, in its ordinary rounds. Nobody has to be at it, and nothing of it answers on the internet. An answer counts by the hour the mailbox received it, however late the PC reads it. A square taken back, or over, takes its list out of the mailbox: a tablet that finds no list there says that the square is of no use.
7. **A new mailbox in the scan form**, for both ways of scanning: address and app password are typed once on the PC, tried before anything is made, and kept locked as before (ADR-0034). Nothing about the mailbox is typed on a tablet. A mailbox may still serve several tablets.
8. **The portal's service worker** answered every address with the start page. It now leaves `/t/` to the network and keeps nothing of it. A browser that still holds the worker of before shows the start page there once; when the new worker takes over it sends that window to the right page.

**What does not change.** The way by code and file, and the scan on the same network (ADR-0030, ADR-0038, ADR-0044), with the packages of tablets linked so. No program was added to the list that travels to the tablets (ADR-0037).

## Consequences
- Away from the office: scan, install, a number. The PC may be off; the tablet works at once and is tied to the PC when it is on again.
- The app file is renewed (programs, and the device mark). Each new app file must be named in the page before the PCs hand out squares for it (runbook).
- Whoever holds **both** the link and the number before the tablet is linked can take its place, or stand in for the PC to that tablet, as whoever holds the pairing file and its code can today. Hence: the number by phone, never beside the link (RISK-52).
- The mailbox's password is in the square, hidden. After a leak of both, change it once («كلمة مرور الصندوق»); it reaches every tablet on that mailbox.
- A network that lets no mail through cannot link a tablet; the app says so.

## Alternatives considered
- **Opening the panel or the server to the internet** (a public address, a tunnel). A new door to the PC for one act a year. Rejected.
- **An approval on the PC when the tablet appears.** He is not at the PC. The number stands in for it.
- **The whole copy by mail.** 184 MB through a mailbox, and only with the PC on. Kept as the way back.
- **The published edition on the tablet, by GitHub's own list.** It would follow the online edition, not his copy, and the API allows sixty questions an hour for each address, shared by everyone behind it. Rejected.
- **The page in the public data repository.** Simpler to publish, but the publishing token could change it. Rejected.
- **The app file in the open, without a lock.** Its programs are not public (ADR-0039). Rejected.
- **A longer secret instead of a number.** Safer on paper, but typed on a tablet in front of others and read out by phone. The mailbox slows guesses, and the second key ends the number's use.
