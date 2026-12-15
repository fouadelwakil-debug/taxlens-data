# ADR-0029: A read-only copy of the platform on the owner's Android tablet

- **Status:** Superseded by ADR-0030 · the Termux way withdrawn by the owner on 2026-12-15 (CR-2026-401: «Termux أنا قفلت الطريقه وعملت طريقه تانيه فإنسي الفكره دي خالص وشيلها من عندنا»). Its scripts (`server/android/`) are removed. What stays, because the tablet app (ADR-0030) runs on it: the server's `readOnly` mode, the sync's vault signature check (`vaultKey`), and the vault's public key, now in `server/vault-public-key.json`.
- **Date:** 2026-12-13
- **Deciders:** Owner («عندي تابلت شغال اندرويد وعاوز اعمل نسخة محلية علي الجهاز بنفسه من غير ما احتاج اشتغل علي الانترنت», «احنا دلوقتي عملنا نسخة علي جهازي كسيرفر صح ؟», go-ahead «تمام», 2026-12-13)
- **Related:** ADR-0027 (internal server), ADR-0023 (signed vault), ADR-0017 / ADR-0020 (signed app), NFR-AVL-02, RISK-09, RISK-39, CR-2026-382

## Context
The owner wants the platform on his Android tablet with no connection, the way the internal server (ADR-0027) holds a whole copy on his PC. The browser's offline cache (FR-PORT-01, FR-PORT-03, NFR-AVL-02) keeps the app, the vault and only the files a page has already asked for, Android may clear it when space runs low, and a first visit alone is not enough to open offline (found 2026-12-13: the app switches to the second design after the first sign-in, and that copy is downloaded on the next visit). The owner declined improving the cache and asked for a copy on the device.

The app relaxes the signed-vault rule of ADR-0023 on `127.0.0.1` (the local test build), so a copy served from `127.0.0.1` on the tablet would accept an unsigned vault on a device that has not pinned the key yet.

## Decision
- **The same server program, in read-only mode,** inside Termux on the tablet (`server/android/`, Node.js from Termux's own packages, standard library only). It holds the whole published copy (about 270 MB: app, vault, side files, libraries, portal) in `~/taxlens/site` and serves it on `http://127.0.0.1:8787/`.
- **`readOnly: true`** in its config: no publishing (PUT and DELETE answer 403), no backups, and nothing that arrives with another host name or a proxy header (403), so the copy cannot be opened from outside the tablet even by mistake. The sign-in gate of ADR-0027 works as on the PC.
- **The sync checks the vault before it reaches the disk.** `vaultKey` in the config is the vault's public signing key (`vp`, not a secret; recovered from the signatures of the 21 signed vaults in the repository's history, all of which verify with it). When `vault.json` on GitHub changed, the sync fetches it first and refuses the whole repository's update when the signature fails or the vault is older than the one on the tablet. A read-only copy without `vaultKey` does not sync. The app file keeps its own check: the portal verifies its signature on every open (ADR-0020).
- **Updates when there is a connection:** every 30 minutes and with `sync.sh`; changed files only. With no connection the copy keeps working on the last vault it took.
- **Starts by itself** when Termux opens (`.bashrc`) and, with the Termux:Boot add-on, when the tablet starts; `termux-wake-lock` keeps it running in the background.
- The organisations' logos the app names on the GitHub portal are mapped to the server's own portal copy (`tl-server.js`), which helps the PC as well.
- Delivered as one archive (`TaxLens-Tablet.tar.gz`, built with `server/android/pack.sh`) and one command in Termux; the private source repository is not reachable from the tablet.

## Consequences
**Positive.** Every platform and page, every library and every side file open with no connection; Android does not clear the copy; the vault on the tablet is checked like the app's.
**Negative / risks.** A second device holds the encrypted data (RISK-39): a lost tablet gives a thief the vault to guess passwords against offline, as the public vault already does, plus whatever is open in the browser if the tablet is unlocked. Chat, tasks, monitoring and map backgrounds still need the internet. If the vault signing key is ever changed, the tablet refuses new vaults until its config gets the new key (the sync says so in its log). Android may stop Termux if battery optimisation is left on. Termux and Termux:Boot are third-party apps installed by the owner from F-Droid or GitHub.

## Alternatives considered
- Improving the browser cache (pre-download every file, ask for persistent storage): offered first, declined by the owner.
- Reaching the PC server over Wi-Fi or Tailscale: needs the PC on and a network, so it does not meet «من غير إنترنت».
- A copy that can also publish: rejected; one place publishes (GitHub and the PC, ADR-0027 D1), and a writable copy on a mobile device would widen RISK-37.
- Making the app strict on `127.0.0.1`: would change the app and break the local test build; the check in the sync gives the same protection for this copy.
