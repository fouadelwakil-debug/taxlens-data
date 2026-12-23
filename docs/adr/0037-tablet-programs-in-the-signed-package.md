# ADR-0037: The tablet app's programs updated inside the signed package

- **Status:** Accepted
- **Date:** 2026-12-19
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0017 (app signing), ADR-0020 (automatic release), ADR-0023 (vault signing), ADR-0030 (tablet app), ADR-0031 (several tablets), RISK-40, RISK-44, CR-2026-410, CR-2026-419

## Context
The tablet app (ADR-0030) carries its Node.js programs inside the app file (`TaxLens.apk`): `tablet-app.js`, the read-only server, the package and mail code, and the helpers they need. The data, and since CR-2026-389 the platform itself, reach the tablets in the encrypted package. The programs did not: every change to them (CR-2026-410 for one) needed a new app file, built here, carried to each tablet and installed by hand. The owner said he cannot keep doing that («مش هقدر اعمل APK جديده وانزلها»), and in the review of 19 December approved moving the programs into the package.

A package is locked and authenticated with the tablet's pairing key, so only the PC can make one. That is enough for data, which is further checked (the vault's own signature, ADR-0023). It is not enough for programs: a program runs with everything the tablet app can reach, and the PC is a much larger target than the signing key held by the release workflow. The platform itself (`app.html`) is already run only when its signature checks against keys the start page carries (ADR-0017).

## Decision
1. **A fixed starter.** The app file carries `boot.js`, which is never replaced by a package. The app starts it instead of `tablet-app.js`. It also carries `code.json` (the version and list of the programs inside the app file) and `code-keys.json` (the public halves of the platform's signing keys, taken from the start page when the app file is built).
2. **A signed list, not the programs, is published.** The `tablet-code` workflow of `taxlens-src`, on each change to one of the programs on `main`, writes `tablet-code.json`: the version (Cairo time of the last commit that changed one of them, `YYYYMMDDHHmm`) and the SHA-256 of each program. It signs it with the platform's signing key (the same key and format as `app.html.sig`), checks the signature against the start page's keys, and publishes the list and `tablet-code.json.sig` beside the published copy. The programs stay in the private repository; the public copy holds names and hashes only.
3. **The PC sends what it holds, when it is what was signed.** The PC syncs the list with the rest of the published copy. For each tablet that has said in its answer that it takes programs (`cap: 1`, sent only by an app file with the starter), and only when the list's signature checks against the start page's keys on the PC and the PC's own server folder holds exactly the listed programs, the package carries the list, its signature and the programs (`code/<name>`). Otherwise none of them is in the package, and a tablet with an older app file gets packages without them. (CR-2026-463: it is also not sent a place of the copy that its programs do not know, ADR-0030 amendment.)
4. **The tablet puts them in a waiting room.** A package's programs are written to `private/code-in/`, never over the running programs and never outside the private folder. The usual package checks apply (pairing key, every file against the package's list).
5. **The starter decides, at every start.** It installs a set from the waiting room only when the list is signed by a key in `code-keys.json`, every program matches its hash, and the version is newer than the app file's; the set goes to `private/code/<version>/` with its list and signature. It then runs the newest installed set that passes the same checks again (a file changed on the device afterwards fails them) and is not marked bad, or the app file's programs.
6. **Going back by itself.** A set that stops before 90 seconds at three starts in a row is marked bad, and the starter uses the next good set or the app file's programs. The two newest sets are kept.
7. **New programs start with the app.** The running process is not replaced in the middle of its work: a set received now runs from the next start of the app. Each answer says which programs run (`cv`) and which the app file holds (`cb`); the control panel shows it on the tablet's card, and «فحص شامل» names a tablet still on older programs and a PC whose programs are not the published ones.
8. **One last app file.** The starter has to be inside the app file, so each tablet installs the app file of CR-2026-419 once, over the earlier one (same signing key, pairing kept). Changes to the starter itself still need an app file; it is kept small for that reason.

## Consequences
- After that one install, changes to the tablet's programs reach every tablet with its next package, with no file to carry.
- Running new programs needs two things an attacker would have to get together: the platform's signing key (a GitHub secret of the release environment) and the pairing key of the tablet (on the PC, under Windows data protection). Either alone is not enough.
- The public copy gains two small files that list the programs' names and hashes. They say nothing that is not already in the documentation and contain no code.
- The PC's server folder now has to be the published one for programs to flow: copying new server files to the PC is still a step (as for the panel); «فحص شامل» says when it was missed.
- A set that misbehaves without stopping (wrong answers, not a crash) is not caught by the starter; it is caught by the usual tests before release and fixed by a newer set.

## Alternatives considered
- **Programs signed by the PC.** The PC holds the pairing keys already; one more key there would not add a second lock. Rejected.
- **Publishing the programs themselves for the tablets to fetch.** Puts the private server code in the public repository and needs a network path the tablets do not have (they work offline). Rejected.
- **A new app file for every change, as before.** Safe, and the cost the owner asked to remove. Kept only for the starter.
- **Replacing the programs in place without a starter.** A broken set would stop the app with no way back short of reinstalling. Rejected.
