# ADR-0027: The platform also runs on an internal server (the owner's PC first), reached through Tailscale Funnel

- **Status:** Accepted · stages 1, 2, 3 and 5 live since 2026-12-13 (CR-2026-375, CR-2026-376); GitHub kept side by side until the owner closes it · **amended 2026-12-21 (CR-2026-455): stage 5 (Tailscale Funnel, the internet address) withdrawn by the owner**, see the amendment at the end
- **Date:** 2026-12-13
- **Deciders:** Owner («انا مش عاوز انشر اي بيانات اونلاين في الاساس وعاوز استخدم سيرفر داخلي…», «انا موافق علي ترشيحك ومش هنقفل GitHub لحد مااقولك», «حمل وانشر», 2026-12-13)
- **Related:** ADR-0001, ADR-0004, ADR-0005, ADR-0017, ADR-0020, ADR-0023, FR-AUTH-19, FR-AUTH-20, RISK-36, RISK-37, CR-2026-375; design `taxlens-src/docs/superpowers/specs/2026-12-13-internal-server-design.md`

## Context
The owner does not want the platform's data stored with a third party. The encrypted vault and data files are on a public GitHub repository (ADR-0001), readable by anyone. He wants one machine he controls to hold the platform, its data and its code, his PC now and a real server later, while users still open the platform from anywhere.

## Decision
- A small server program (`taxlens-src/server/`, Node.js standard library only) serves the portal and the published files from `Documents\TaxLens\site\` on the owner's PC, listening on 127.0.0.1 only.
- The server puts an address shim first in the portal page: every address of the data repository on GitHub becomes the same path on the server, so the signed app runs unchanged.
- **Sign-in gate.** Each user's bundle holds a random 256-bit gate secret (`g`); the vault names only its SHA-256 per user (`access.gate`) and who may write there (`access.gw`). Before sign-in the server hands out only the app, its signatures, `version.json`, sounds and libraries, and one user's sign-in record at a time (a record of the same shape for a name that does not exist). The browser opens the record with the password as before and proves the gate secret; the server then opens a 12-hour session cookie (HttpOnly, Secure, SameSite=Strict). The password and the platform keys never reach the server. Five wrong attempts lock a name for 15 minutes.
- **Publishing to both** (owner's decision D1): every write that GitHub accepts from the admin screen is written to the server too (single files and multi-file commits); only admins and data uploaders may write; a vault must be signed and not older than the one there; the previous file is kept. The server also brings what was published on GitHub every 15 minutes and never steps the vault back.
- **Releases without GitHub:** a signed release placed in `incoming\` is activated only if its signatures check against the release keys pinned from the portal and every library is named by the signed app with its SHA-384.
- **Internet:** Tailscale Funnel (approach chosen by the owner): fixed `*.ts.net` HTTPS address, no port opened on the router, the relay cannot decrypt (TLS ends on the PC). The server answers nothing to the internet until the sign-in gate is on; a request counts as from the internet when it names another host or carries a proxy header (Tailscale rewrites Host to this machine).
- GitHub stays as it is until the owner says (D1, D2). Chat, monitoring, the activity log, e-mails and story narration stay on their outside services (D3). A daily copy of the data is kept on the PC for 7 days (D4).

## Consequences
**Positive.** The encrypted data can no longer be downloaded without signing in (on the server). The data live on a machine the owner controls. Moving to a real server is copying one folder.
**Negative / risks.** The PC is a single point of failure (power, sleep, Windows updates, disk) and the daily backup is on the same disk (RISK-36). A program reachable from the internet is a new trust boundary (RISK-37). Until GitHub is closed, the encrypted data stay public there too.

## Alternatives considered
Cloudflare Tunnel (needs a domain; Cloudflare terminates TLS), router port forwarding (the PC directly on the internet, rejected), VPN only (safest, every user installs an app first). See the design document, §4.

## Amendment 2026-12-21: the internet address withdrawn (CR-2026-455)
- **Owner:** «موضوع taiscale انا لغيته مابقاش شغال» (21 December 2026).
- **Now:** the internal server has no internet address. It answers on the PC (`127.0.0.1:8787`) and, when the owner opens it from the panel, on the office network over HTTPS (ADR-0041, RISK-50). Outside the office, people use the GitHub edition. Tablets are unaffected: they never used the internet address (packages by mail, ADR-0030; pairing on the office network, ADR-0038).
- **RISK-37 closed.** Trust boundary 6 is now the office network.
- **Left in the programs, unused:** `6-funnel.cmd`, `7-funnel-off.cmd` and the server's handling of proxy headers (they make any request that comes through a proxy count as from outside, which stays correct). Removing them is a separate change if the owner wants it. The panel's Funnel row and orders were removed on 2026-12-23 (CR-2026-462).
- Not checked from here: the Tailscale state on the owner's PC (the session cannot see it); this records the owner's statement.
