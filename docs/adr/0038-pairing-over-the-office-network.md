# ADR-0038: Pairing a tablet over the office network with the code only

- **Status:** Accepted · unchanged; since CR-2026-464 (ADR-0044) there is a second way beside it, by one scan; and since CR-2026-465 (ADR-0045) a third, for a tablet on another network
- **Date:** 2026-12-19
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0028 (control panel), ADR-0030 (tablet app and packages by mail), ADR-0031 (several tablets), ADR-0037 (tablet programs in the package), RISK-40, RISK-45, CR-2026-415, CR-2026-422

## Context
A tablet is paired once (ADR-0030): the PC makes a pairing file locked with a one-time code shown on its screen, the owner carries the file to the tablet by cable or Quick Share and types the code. Carrying the file was the clumsy part, and once the code was lost before it was typed (CR-2026-415). The owner said he pairs every tablet himself, once, in his office, with the PC and the tablet on the office network; after that the tablet goes to its holder and is never on that network again. In the review of 19 December he accepted pairing over that network when told it opens the PC on the office network for a short time.

The PC's server and panel listen on `127.0.0.1` only (ADR-0027, ADR-0028), and that does not change.

## Decision
1. **A window, opened by the panel only.** When the panel makes a pairing or a new code for a tablet that has never answered, it also opens a window on the office network: UDP 8796, which answers the fixed question `TAXLENS-PAIR?` with the window's port only, and TCP 8795, which hands out that tablet's pairing file and nothing else (`GET /taxlens-pair`) and takes the tablet's proof (`POST /taxlens-pair/done`). Any other path is 404. No platform page, data, vault or panel is reachable through it.
2. **What travels is already locked.** The file is the pairing file of ADR-0030, locked with the code (AES-256-GCM, key by scrypt N=2^15). The code is never on the network: the owner types it on the tablet. A copy of the file taken from the network is as useless as a copy of the file today without the code.
3. **Short and single.** The window closes after ten minutes, when the tablet proves it opened the file (HMAC with the pairing key over a random number of this window, checked on the PC), when the owner presses «اقفل النافذة» or «خلاص»; one window at a time. An address that asks more than twenty times gets no more answers. Every hand-out, proof and close is in the panel's log with the address it came from, never the code.
4. **The tablet finds the PC.** «اربط من شبكة المكتب (بالكود بس)» in the tablet app asks the network, takes the file, opens it with the typed code and sends the proof. When the network does not let the question through (some office Wi-Fi keeps devices apart), the panel shows the PC's address to type on the tablet. The file and code path of ADR-0030 stays as it was.
5. **After pairing, nothing changes.** Updates go by mail exactly as before; the network is not used again.
6. **Switch.** `"lanPair": false` in the PC's `server\config.json` keeps the window from ever opening.

## Consequences
- Pairing is: on the PC «ربط تابلت جديد» (or «كود ربط جديد»); on the tablet «اربط من شبكة المكتب» and the code. No file to carry.
- Windows asks once, the first time, whether Node.js may receive connections on the network; the owner allows it for private networks. Without that the tablet does not find the PC and the file path still works.
- For ten minutes at most, a device on the office network can fetch a locked pairing file. Without the code it opens nothing, and the owner pairs where he can see the code on his own screen.
- The question and answer on UDP reveal that a TAX Lens panel is waiting on that network; nothing else.
- The tablet app needs the app file of CR-2026-419/422 (the same one last app file of ADR-0037).

## Alternatives considered
- **A QR code read by the tablet's camera.** Needs a code-reading library inside the app file (an outside dependency and a camera permission) for a step done once per tablet. Rejected; the code is typed once as before.
- **Keeping the server on the network all the time.** Would put the platform and the data on the office network. Rejected.
- **Updates over the network when the tablet is in the office.** The tablets live away from the office; one path (mail) is simpler to secure and to explain. Rejected.
