# ADR-0047: A read-only copy on a Windows laptop, brought on a flash drive

- **Status:** Accepted; points 3 and 5 amended by ADR-0048 on the same day (a laptop can be linked by mail)
- **Date:** 2026-12-31
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0017 (signed releases), ADR-0023 (signed vault), ADR-0027 (internal server), ADR-0030 (the read-only copy, the tablets' app), ADR-0035 (the server on an external drive), ADR-0041 (office network), ADR-0045 (a tablet linked from any network), RISK-39, RISK-54, CR-2026-475

## Context
The platform is wanted on a laptop, a phone and a tablet that are not the owner's and are not in his office, in a few minutes and a few presses. The devices stay with the person who uses them; his PC does not stay there. Android phones and tablets have the app and the square that is taken along (ADR-0045). A laptop had two ways, neither good for this:

- the office-network door (ADR-0041): it works only while the PC is on the same network, and shows a warning about its certificate;
- the online edition: no installation, but it is not a copy, and it opens without a connection from the second visit only (NFR-AVL-02).

He was shown the choice and approved a copy on a flash drive («موافق ابني»), with nothing changed in the platform or in the PC's server programs.

## Decision
1. **A flash drive with two things on it:** «TAX Lens.cmd» and the folder `TaxLens-Files` (the published copy, the programs, Node.js for Windows as its makers signed it, and a list with the SHA-256 of every file). One double click on the laptop puts the copy in the user's own folder (`%LOCALAPPDATA%\TaxLens-Copy`), opens the platform's window, and leaves an icon on the desktop. Then the flash is not needed.
2. **The programs are the PC's own server in read-only mode** (`taxlens-server.js`, `sync-from-github.js`, as on the tablets), started by a small program, `laptop/laptop.js`. It answers on `127.0.0.1` only, publishes nothing, and keeps every data file behind sign-in.
3. **No secret, so no pairing.** The first plan was the tablets' way: a number, a mailbox, packages from the PC. A Windows laptop that belongs to someone else is no place for the password of the tablets' mailbox, and typing a number is one more step. The copy is instead what is public already, encrypted, and it renews itself from the same public address the online edition reads. Nothing on the flash or the laptop opens anything without the user's own password.
4. **What is taken is checked.** From the flash: each file against the list, the vault against its signature, and nothing is put in place before all of it is right. From the network: the vault only with a good signature and never an older one, each file against Git's hash; the platform's own file is checked by the start page as everywhere (ADR-0017). A flash that is older than the copy on the laptop takes nothing back.
5. **Something newer is taken before the sign-in screen**, for a minute and a half at the most, with «افتح دلوقتي» beside it. With no connection, or an answer that is slow, the platform opens on what is there.
6. **A window of its own:** Edge (on every Windows 10 and 11), then Chrome, with no address bar and a profile of its own, so the user's browser, its extensions and its saved passwords have no part in it, and it does not offer to save the platform's password.
7. **It leaves the laptop alone:** no administrator rights, no service, nothing at start-up, no change to the registry. The program ends twenty minutes after its window is closed. `remove.cmd` on the flash takes the copy and its icons away.
8. **When the laptop refuses it** (a workplace that lets no program run from a flash), «TAX Lens.cmd» opens the online edition by itself.
9. **The flash is made on the PC** by `Laptop-Flash.cmd` (`laptop/make-flash.js`): one double click, a page that shows how far it is, and it starts by itself when one flash is there. It reads the PC's copy only if the platform file and the vault carry good signatures, takes only what the server hands out, writes only what changed, reads all of it back, and ends with a rehearsal: the flash's own programs are run on the PC, in a temporary folder, from the copy to the sign-in screen.

**What does not change.** The platform, the vault, keys, users, permissions, the PC's server programs and the tablets. The laptop copy is a new reader of what is published.

## Consequences
- On the laptop: put the flash in, open it, double click, sign in.
- A new account must be published before the flash is made, or the laptop must be online the first time.
- The laptop has what the online edition has. An update that a data owner put on the PC and the admin has not published yet reaches the tablets by mail but not the laptop (ADR-0040).
- The laptop's own programs are renewed only by a flash that is made again. They are small, and the platform itself renews online.
- An office network that inspects or proxies all traffic may stop the renewing; the copy goes on working, and renews from another network.
- Some protection programs report a program that is started from a flash. On a laptop that a workplace manages, its IT must agree first, or the online edition is used.
- The copy takes about half a gigabyte on the laptop.

## Alternatives considered
- **The tablets' way on the laptop** (number, mailbox, packages). One more step, and a mailbox password on a machine that is not the owner's. Rejected.
- **The encrypted external drive (ADR-0035).** It is the owner's own server with his secrets, for his own machines. Rejected.
- **A certificate the laptop trusts, for the office-network door.** The door ends when the PC leaves. Rejected for this.
- **An installer (.exe, .msi).** Without a paid signing certificate Windows warns against it in red. A `.cmd` on a flash with a signed Node.js does not. Rejected for now.
- **The online edition made to work fully without a connection** (all files kept by the browser). No program and no flash, on every kind of device. It is a change in the platform and the portal and needs its own review: roadmap 16.
