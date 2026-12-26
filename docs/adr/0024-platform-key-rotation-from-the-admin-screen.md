# ADR-0024: Platform key rotation from the admin screen

- **Status:** Accepted (2026-12-11, owner's approval «اعملهم انا موافق»)
- **Deciders:** Platform owner
- **Related:** ADR-0002, ADR-0006, ADR-0007, ADR-0014, ADR-0023, FR-ADM-15, RISK-10, runbook §5, CR-2026-344

> Since CR-2026-468 the card is the row «تغيير مفاتيح المنصات» in «إدارة المنصة» ← «الإعدادات»; what it does is unchanged.

## Context
Each platform has one AES key (ADR-0006), copied into the bundle of every user who may see it. Someone who leaves can keep a copy of that key. Because the repository is public, they can then read everything published under it later. The runbook asked for a rotation after removing anyone and at least once a year, but the steps ran on the owner's computer and the runbook itself was not sure the admin screen could do it. No rotation had ever been recorded.

## Decision
A card «تدوير مفاتيح المنصات» in the admin screen lists every platform with its last rotation and the date the next one is due (one year later), and a button per platform. The button:
1. Makes a new 256-bit key and saves it first as `ops.pending` (inside the admin box of ADR-0023) with a vault publish. If anything stops later, pressing again («كمّل التدوير») continues with the same key.
2. Re-encrypts the platform's side files and verifies them by reading them back: story packs (every scene layer under that key, other layers untouched), and for Facilitation `simpr/`, `simpr20/`, `simpx/`, `simpp/`. A file that already opens with the new key is skipped, so a second run finishes a partial one. All files go in one commit (git data API).
3. Publishes the vault: the platform box, its goal, and its notices under the new key; the new key in `pk`; new bundles for every user who has the platform and for every admin, with `rev` raised so their open sessions close within two minutes and they sign in again; the date in `ops.rot`; the old key in `ops.retired` (admins only, used to bring back an older version through «رجوع»); `ops.pending` removed. It then reads the vault back and checks that the box opens with the new key.

**Blind index stays stable.** The registration-number lookup (ADR-0007) uses an HMAC of the number as the file key. Re-keying it would need every registration number again. At the first rotation of Facilitation, the old key is kept as `_ik` inside the encrypted Facilitation box, and the lookup, the e-invoice tab and the data update centre use `TL_IDXKEY('simp')` for the HMAC. Only users who can open the box get `_ik`. A person who left can compute ids, but the shard contents are encrypted with the new key, so ids alone reveal nothing.

**Story fingerprints are not carried over.** Scene fingerprints (`h`, RISK-23) are an HMAC with the platform key and are public. Carrying the old key would let a person who left confirm guesses about future narration. Scenes fingerprinted with the rotated key therefore count as stale and stay silent until their narration is generated again; the tool says how many.

## Consequences
**Positive.** A person who left cannot read anything published after the rotation. The owner does it in one click from any device, and the date is recorded.
**Negative.** Users of the platform sign in again. Some story scenes need their narration again (ElevenLabs credits). For a few minutes during step 2, files already moved to the new key cannot be opened by sessions that still hold the old one.
**Residual.** Everything published before the rotation stays readable in Git history to whoever kept the old key (accepted, RISK-10). Rotating the admin key itself is not covered.

## Alternatives considered
- **Owner's computer with `keys.json`:** needs that computer and the raw sources; this is what never happened.
- **Rebuild the lookup ids with the new key:** needs every registration number, which only the weekly source files hold.
- **Keep old keys for story fingerprints:** reopens RISK-23 for exactly the people the rotation is meant to stop.
