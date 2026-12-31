# Non-Functional Requirements

Organised by ISO/IEC 25010 quality characteristics. **Status** gives today's measured or observed state:
- *Met*: the target is met today.
- *Partial*: some of the target is met.
- *Gap*: the target is not met.
- *Unmeasured*: the target needs a measurement to be set up.

## Security (confidentiality, integrity, accountability)

| ID | Requirement | Target / measure | Status |
|---|---|---|---|
| **NFR-SEC-01** | All published tax data shall be encrypted at rest | 100% of files under `vault.json`, `simpr/`, `simpr20/`, `simpx/`, `story/` are AES-256-GCM ciphertext | Met |
| **NFR-SEC-02** | Decryption only on the user's device with their password | No plaintext data or password leaves the browser | Met |
| **NFR-SEC-03** | Password-derived keys resist offline guessing | PBKDF2-SHA256 ≥ 600,000 iterations (OWASP); minimum password length ≥ 12 for new passwords | Met for new and re-published bundles (CR-2026-312); remaining 200,000 bundles are re-wrapped at the next user publish |
| **NFR-SEC-04** | Per-platform isolation | A user without platform key K cannot read platform K | Met |
| **NFR-SEC-05** | Revocation | Revoked user signed out ≤ 2 min; platform key rotated after revoking anyone who had it | Partial (sign-out met; key rotation not a documented step) |
| **NFR-SEC-06** | Integrity of the app delivered to users | App release is verifiable (signed hash or protected branch + 2-person review) | Met (CR-2026-317): releases signed with the owner's key, checked by the portal |
| **NFR-SEC-07** | Secrets not exposed in public files | No API keys or tokens in plaintext in the repo | Gap (Google Maps key, RISK-04) |
| **NFR-SEC-09** | Secrets not kept on the device | Tokens and service keys only in the encrypted bundle and in memory; none in localStorage | Met (CR-2026-309) |
| **NFR-SEC-10** | Third-party code integrity | Every library pinned and loaded with SRI from the platform's lib/ folder; workers built from verified text | Met (CR-2026-310, CR-2026-311) |
| **NFR-SEC-11** | Limits on where the app may send data | Content-Security-Policy with a connect-src allow-list; blocked requests logged | Met (CR-2026-311, ADR-0019); images, media and frames still allowed from any https host |
| **NFR-SEC-08** | Accountability | Sign-in, publish and admin actions logged with user and time | Met (activity log restored 2026-11-30; log kept 180 days in the Apps Script sheet) |

## Privacy

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-PRIV-01** | Only aggregated figures are published | No taxpayer names, IDs, registration, booking or transaction numbers in published payloads (except the HMAC blind index, ADR-0007) | Met by design <!-- VERIFY with sample decrypt --> |
| **NFR-PRIV-02** | Data shared into chat is controlled | Shared figures/charts are aggregates only; chat retention defined | Retention one year, daily job in Supabase (CR-2026-323) |
| **NFR-PRIV-03** | Compliance with Egypt Personal Data Protection Law 151/2020 | Data-processing record and retention policy exist | Gap (no document) |

## Performance efficiency

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-PERF-01** | Repeat open (cached, same version) | Interactive ≤ 3 s on mid-range phone | Unmeasured |
| **NFR-PERF-02** | First open / new version | ≤ 20 s on 10 Mbps for the 5.2 MB app; progress shown; 45 s timeout then cached fallback | Met (CR-2026-200: ready in 2.3 s on emulated 9 Mbps phone, 10.5 s on 1.6 Mbps; login pressed early is queued) |
| **NFR-PERF-03** | Sign-in (key derivation + decrypt all platforms) | ≤ 4 s on mid-range phone | Met (CR-2026-200: sign-in 0.2–0.9 s, home ready 0.9–2.3 s, phone CPU ×4) |
| **NFR-PERF-04** | Single-record lookup | Downloads 1 of 64 shards (~330 KB) | Met |
| **NFR-PERF-05** | App bundle size budget | ≤ 6 MB; alert at 5.5 MB | Met, above alert level (5.65 MB raw after the English activity and office names, CR-2026-201; lazy loading proposed) |

## Reliability and availability

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-AVL-01** | Service availability | Inherits GitHub Pages / API (~99.9%) | Met |
| **NFR-AVL-02** | Offline use | Last app + vault usable with no connection, with a banner | Met from the second visit on a device. Found 2026-12-23 on the live portal: a first visit keeps the app under the name of the first design, the next one looks for the second, so a device opened once does not open without a connection (roadmap 13) |
| **NFR-AVL-03** | Fallback paths | Contents API → raw host → cache | Met |
| **NFR-AVL-04** | A Windows laptop outside the office opens the platform with no connection | From a copy of its own, after one double click on a flash drive; ready on the first visit | Met (ADR-0047, CR-2026-475; linked by mail since ADR-0048, CR-2026-476): `laptop/tests/t_laptop.py` and `t_mail.py` on a real Windows, on made-up files and a made-up mailbox |
| **NFR-REL-01** | Recoverable releases | Previous stable app restorable ≤ 15 min | Met (Git revert to an earlier signed release with `force:true`; the unsigned `backup/` copy was removed in CR-2026-365 because the portal refuses an unsigned app) |
| **NFR-REL-02** | Concurrent admin publishes do not lose changes | Merge-on-publish + verify | Met |
| **NFR-REL-03** | Data backups | Vault snapshot before each schema change; Git history | Partial (one manual backup, 2026-11-09) |

## Usability and accessibility

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-USE-01** | Arabic-first, RTL, Egyptian-friendly wording | All screens RTL; Arabic numerals and months | Met |
| **NFR-USE-02** | English available | Language switch on every page | Met |
| **NFR-USE-03** | Responsive | Usable at 360 px width | Met (responsive safety net) |
| **NFR-ACC-01** | Accessibility | Reduced-motion respected; font size adjustable; WCAG 2.1 AA contrast; no text under 13 px; controls of 32 px or more (under a finger 40, and 36 inside a row of choices) | Met on made-up data (CR-2026-468): 132 screens measured on the picture itself on a computer and as many on a phone, and axe-core on 37 pages with no finding; not tried with a screen reader |

## Maintainability and portability

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-MNT-01** | Source under version control | 100% of sources and build scripts in Git | Gap (RISK-01) |
| **NFR-MNT-02** | Modularity | New platform without editing other platforms | Met (ADR-0006) |
| **NFR-MNT-03** | Automated checks before release | `check_docs.py` + smoke test (Playwright sign-in, each platform renders) | Partial (docs check added; smoke test is manual) |
| **NFR-MNT-04** | ETL parity | In-browser ETL output equals reference scripts for the same input | Unmeasured |
| **NFR-PORT-01** | Browsers | Latest Chrome, Edge, Safari, Firefox; data update centre needs Chromium | Met |

## Compatibility / supply chain

| ID | Requirement | Target | Status |
|---|---|---|---|
| **NFR-SUP-01** | Third-party scripts pinned and verified | Versions pinned (met); Subresource Integrity on CDN loads | Partial (RISK-07) |
