# ADR-0039: The PC's server programs updated with one press

- **Status:** Accepted · built 2026-12-19 (CR-2026-423); turned on for a PC once its key is added to `server/update-keys.json` · amended 2026-12-23 (CR-2026-463): one press, and the page comes back by itself
- **Date:** 2026-12-19
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0017 (app signing), ADR-0020 (automatic release), ADR-0027 (internal server), ADR-0028 (control panel), ADR-0034 (PC secrets locked), ADR-0035 (portable drive), ADR-0037 (tablet programs), RISK-46, CR-2026-423

## Context
The platform reaches the PC by itself (sync from the published copy) and the tablets now take their programs in the package (ADR-0037). The PC's own programs did not: each change to the server, the panel or the package code was copied to the PC by hand, from a session that could reach the PC. When the PC was away the change waited (19 December). The owner approved removing that dependency in the review of 19 December («أبدا»).

The server's source is private and stays private. The PC cannot read the private repository, and this session cannot set new release secrets.

## Decision
1. **A key per PC, made on the PC.** «فعّل التحديث بزرار» in the panel makes an RSA key (3072 bits) on the PC. The private half is kept with the PC's other secrets, locked by Windows data protection (`private\update-key.json`, ADR-0034). The public half is written beside the programs (`server\update-key.pub.json`) and added to `server/update-keys.json` in the source repository. A key is public: adding it needs no secret.
2. **A locked bundle, a signed list.** The `server-code` workflow, on each change to a file of `server/` (not tests, not the tablet app's folder, never `config.json`), packs the programs, locks them with a fresh AES-256-GCM key, wraps that key to each listed PC key (RSA-OAEP, SHA-256), and signs the list (version, bundle hash, wrapped keys, the hash of each program) with the platform's signing key. It publishes `server-code.json`, `.sig` and the locked `server-code.bin` beside the copy. Without a PC's private key the bundle is unreadable; without the signing key it cannot be replaced.
3. **The PC offers it; the owner presses.** The PC syncs the three files with the rest of the copy. The panel's first page shows «فيه تحديث لبرامج السيرفر (<version>)» and «حدّث السيرفر» when the signed list is for this PC and newer than what it runs; «فحص شامل» says so too.
4. **Applying.** `server-update.js apply` checks the signature against the start page's keys on the PC, the bundle's hash and every program's hash after opening it, refuses names outside the server folder or `config.json`, keeps the programs of before in `backups\server-<time>\`, writes each program through a `.part` file, and records the version. The panel then restarts the platform's server, starts a new panel on the new programs and closes itself.
5. **Going back by itself.** A watch started with the apply waits up to 90 seconds for the new panel to answer; if it does not, it puts back the programs of before and starts the panel again. `server-update.js rollback` does the same by hand.
6. **Never to the tablets.** The bundle is not sent in tablet packages and not packed into the tablet app file.

## Consequences
- After the key is added once, a server change reaches the PC with one press, with no session that can reach the PC.
- One more key to keep: if the PC's secrets do not open (another Windows account), the update is not offered; the programs keep running as they are.
- A copy on the drive has no key of its own unless one is made there; it gets the programs at the next «خد الشغل على الهارد» as before.
- The page comes back by itself after an update, signed in with a one-time ticket the panel hands it (ADR-0028, amendment of CR-2026-463); before that change the owner opened the panel again from its icon. When the new programs do not answer and the ones of before come back, the page comes back on those and says so.

## Alternatives considered
- **Publishing the programs as they are.** Puts the private server code in the public repository. Rejected.
- **A shared secret held by the workflow and the PC.** Needs a new release secret (not reachable from this session) and a secret on the PC that equals one on GitHub. Rejected for a public key per PC.
- **Updating automatically without a press.** The owner asked for one press; a restart of the panel mid-work is his call.
