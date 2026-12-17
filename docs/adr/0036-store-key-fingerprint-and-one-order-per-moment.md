# ADR-0036: A fingerprint of the store key, and one order for each moment of the portable drive

- **Status:** Accepted
- **Date:** 2026-12-17
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0034, ADR-0035, RISK-42, RISK-43, CR-2026-413

## Context
ADR-0035 put a copy of the server on a BitLocker drive, with one active copy at a time. In use it asked the owner to keep track of two roles and to press, in the right order, «حدّث النسخة», «خلّي الهارد ده الشغال», «خلّي النسخة دي الشغالة», with the drive's secrets password typed twice at every update and a box to tick for the source files. On the first real day he made the drive the active copy, could not send to a tablet from the PC, and pressed the take-over meant for a lost drive (CR-2026-412). His words: «الخطوات دي كتير اوي وبتلغبط فيها عاوزك تسهلها وتبسطها اكتر بكتير».

The password at every update was there for one reason: the drive needs the store key under its own password (`private/store-key.pass`), and the PC had no way to tell that the file already on the drive holds the same store key.

## Decision
1. **A fingerprint of the store key.** When the store key is put under a drive password, the file also records `id`: the first 32 hex characters of HMAC-SHA256 with the store key as the key over the fixed label `tl-lock:store-key-id:v1`. The PC computes the same value from the store key it opens with Windows protection. When they match, the drive already holds this key under its password: an update leaves that file as it is and asks for no password. When the drive has no fingerprint (prepared before this change), another one, or is not a copy yet, the password is asked for as before, once.
2. **What the fingerprint is not.** It is not a secret and it is not derived from the password. It cannot be turned back into the store key (32 random bytes behind a PRF), and it gives no help in guessing the password beyond what the password file already gives. Its integrity is not relied on for secrecy: a changed fingerprint can only make the PC ask for the password, or skip writing a password file that then does not open, which stops that drive from starting and exposes nothing.
3. **One order for each moment.** The panel shows one line, «الشغل دلوقتي على: جهازك» or «على: الهارد», and one button:
   - «خد الشغل على الهارد» on the PC: brings the drive's copy up to date (with the source files when the PC has a source folder set), hands the work to it, and unplugs it. This is `take` in the panel: `prepare`, then `handover`, then eject.
   - «رجّع الشغل للجهاز» when the drive that holds the work is plugged into the PC: the handover of ADR-0035 with what CR-2026-411 added. The first page of the panel says where the work is, with the same button, whenever the work is not on this PC.
   - «صلّح الهارد» when two copies both hold the work: the `demote` of CR-2026-412.
   The rows and buttons of ADR-0035 stay, folded under «متقدم», for the cases the three buttons do not cover (a lost drive, a second drive, an update without moving the work).
4. **Source files.** ADR-0035 copied them only when a box was ticked. The one-button order copies them whenever the PC's `rawSource` is set, because the owner's stated use is to update data from the drive. The box stays in the advanced form. They remain on the owner's admin devices only.

## Consequences
- After one last typing of the password on the owner's existing drive, taking the work and bringing it back need no password on the PC. «Start TAX Lens» on another computer still asks for it: that is the lock that matters away from the PC.
- The owner no longer chooses between «شغالة» and «احتياطية». The cost: a drive that is taken always holds the work, so the PC sends nothing to the tablets until the work is brought back; the first page says so.
- A changed password on the drive keeps the same fingerprint, since the key is the same.
- One more field in `store-key.pass`. A copy of that file was already enough to try passwords offline (scrypt, N=2^17); that is unchanged.

## Alternatives considered
- **Keep asking for the password at every update.** Safe and already built, and the single largest source of friction and of mistyped passwords. Rejected at the owner's request.
- **Store the drive password on the PC under Windows protection.** Removes the prompt too, and puts the password that opens the drive's secrets on the PC, where it is not needed. Rejected: the fingerprint needs no stored password.
- **Compare the two key files directly.** Not possible: one is locked by Windows protection, the other by the password.
- **Let both copies send to the tablets.** Would remove the one-active rule and with it the tablets' protection against replayed packages. Rejected (ADR-0035, item 4).
