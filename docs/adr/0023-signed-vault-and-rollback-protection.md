# ADR-0023: Signed vault and protection against rollback

- **Status:** Accepted (2026-12-11, owner's approval «اعملهم انا موافق»). Transition mode from 2026-12-11; **strict mode from 2026-12-12 (CR-2026-362)**: the owner's user publish gave every bundle the key, an unsigned vault is refused everywhere, and the floor is `seq` 13. Only the local test build (127.0.0.1/localhost) accepts an unsigned vault; a local test can switch strict mode on with `localStorage.tl_vstrict_test = '1'`, and nothing can switch it off
- **Deciders:** Platform owner
- **Related:** ADR-0002, ADR-0006, ADR-0017, ADR-0020, FR-AUTH-17, RISK-33, CR-2026-342

## Context
Since ADR-0017 the app is signed and the portal runs only a verified app, but `vault.json` is not signed. Platform data, bundles and notices are encrypted and authenticated by AES-GCM, so whoever can write to `taxlens-data` without a publisher's bundle (a stolen deploy key, a compromised GitHub session) cannot read or forge figures. They can still:
- put back an older `vault.json` from Git history (old figures, old access list, a user who was removed);
- delete user entries or platform boxes (denial of service);
- change the fields that are not encrypted: `logUrl` (where the activity log is sent), `access.groups`, `uiAll`, `story`, plain notices to everyone (`plat: 'all'`).

## Decision
1. **A signing key for the vault** (ECDSA P-256). The admin's browser makes it at the first user publish after this release and keeps it in a new box `ops` encrypted with the admin key. The public key (`vp`) goes into **every** user bundle; the private key (`vs`) into the bundles of admins and uploaders, the same rule as the GitHub token. Bundles written with the key carry the outer marker `vk: 1`, so a user publish rebuilds every bundle that lacks it.
2. **Every publish signs.** `TL_VAULT_SEAL` (already the last step before every `vault.json` PUT: user publish, `TL_PUBLISH_VAULT`, data update centre) now ends with `TL_VAULT_SIGNV`: `seq` = previous `seq` (or the highest this device has seen) + 1, and `sig` = ECDSA-SHA-256 over `JSON.stringify` of the vault without `sig` and `built`. A publisher without the key cannot publish over a signed vault.
3. **Every reader checks.** At sign-in the vault must verify with the `vp` in the user's bundle; a bundle authenticates `vp` because it is encrypted with the user's password. The device then keeps the public key (`tl_vpk`) and the highest `seq` it accepted (`tl_vseq`) in `localStorage` (neither is secret). Afterwards the vault is checked as soon as it is downloaded: one that does not verify, or carries a lower `seq`, is not cached and not used; the last good copy in the cache is used instead and `vault_rejected` is logged. Live refresh ignores such a vault. A fresh device with no good copy refuses to sign in and says why.
4. **Publishers check before writing.** Before changing the vault, a publisher verifies the copy on GitHub. If it does not verify (for example after a manual restore from Git history, or a platform added from the owner's computer), the admin is asked; only an explicit yes publishes over it, signed with a newer `seq`.
5. **Transition, then strict.** Until a device knows the key and the user's bundle carries `vp`, an unsigned vault is accepted (`legacy`). After every live bundle has `vk`, a release sets `STRICT` in `web/tl_seal.js` and records the live `seq` as a floor, so an unsigned vault is refused everywhere and a fresh device cannot be served a vault older than that release.

## Consequences
**Positive.** Repository write access alone no longer lets anyone change what users see, send the activity log elsewhere, bring back an old access list, or post a plain notice. A rollback is refused on every device that has seen a newer vault.
**Negative.** One more key to look after; it lives only inside encrypted bundles and the admin box. The owner must publish users once after the release. A manual restore of `vault.json` from Git (runbook §4) now needs one publish from the admin screen afterwards, which re-signs it with a newer number. `build/add_plat.js` writes an unsigned vault; an admin publish must follow it.
**Residual.** A device that has never opened the platform cannot tell an older signed vault from the newest one, except for the floor set by the strict release. Bundles of publishers carry the private key, so a stolen publisher password still allows forging (as it already allowed publishing).

## Alternatives considered
- **Public key in the signed app instead of the bundles:** the key would have to exist before the release and be generated outside the admin's browser, which means a secret passing through a build or a chat.
- **HMAC with a key every user holds:** any user who also gained write access could forge.
- **Signing on GitHub (Actions) like the app:** data is published from the admin's browser with the publishing token; routing every data publish through a workflow would add minutes and a second secret path.
