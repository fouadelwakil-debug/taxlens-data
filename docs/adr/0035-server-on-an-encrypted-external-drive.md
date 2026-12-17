# ADR-0035: The server can run from an encrypted external drive

- **Status:** Accepted
- **Date:** 2026-12-15
- **Deciders:** Fouad El Wakil (owner)
- **Related:** ADR-0027, ADR-0028, ADR-0030, ADR-0031, ADR-0034, RISK-40, RISK-42, RISK-43, CR-2026-406, CR-2026-411 (the data and the source files go with the work), CR-2026-412 (two active copies), ADR-0036 and CR-2026-413 (the store key's fingerprint; one order for each moment)

## Context
The internal server (ADR-0027) runs from the owner's PC, so TAX Lens works only where that PC is. The owner wants the same server on an external drive that he plugs into any of his own Windows machines, protected by encryption and opened with a password. He also wants to choose which drive is in use, and to swap drives.

His other devices are Android tablets and iPhones. Neither can open BitLocker or run the server: the tablets keep their own copy (ADR-0030) and the iPhones use the link. His team works from the tablet copies, so a drive server does not need to be reachable from the internet. Windows on his machines is Pro.

ADR-0034 had just bound the tablets' pairing keys to the PC's Windows account. On any other machine those keys would not open.

## Decision
1. **The drive.** The drive is a BitLocker To Go volume, with a password and a printed recovery key. The owner turns BitLocker on in Windows, because it needs administrator rights and its password must not pass through TAX Lens. A copy is never prepared on a drive whose BitLocker protection is not on and open.
2. **The copy.** The copy on the drive is the server folder layout: `server`, `site`, `private`, `logs`, and a portable `node`. Its config keeps the PC's settings, such as the mail servers, but drops the PC's own folders, so it uses its own `site` and `logs`. `private` also carries the server's session secret, so a sign-in is valid on both copies; it is protected by BitLocker. Raw source files go only if the owner ticks the option, which appears only when `rawSource` in `server\config.json` names their folder; the drive then becomes the admin device for those files. The signing keys are kept outside the server folder (`Documents\TaxLens-Signing`), so they never go.
3. **Two locks on one store key.** The same store key that locks the tablet secrets is also kept under a drive password (`private/store-key.pass`, scrypt N=2^17, AES-256-GCM). On the PC, Windows protection opens it as before. On any machine, the password opens it. The file also carries a fingerprint of the store key, so the PC can update a drive that already holds this key without asking for the password (ADR-0036).
   - The password is typed when the drive's server starts («Start TAX Lens»).
   - It lives only in memory: in the environment of the server and the panel that start from the drive, and of the programs they start, never on disk.
   - «Start TAX Lens» checks the typed password itself, even on the PC, where Windows protection would open the key anyway.
   - It is at least 12 characters and different from the BitLocker password.
   - The tablets need no new pairing.
4. **One active copy.** Each copy has a role in `private/role.json`: `active` or `standby`. A copy with no role file is active, which is how the PC behaves today.
   - Only the active copy sends to the tablets, reads their answers, clears their mailboxes, and pairs or unpairs a tablet.
   - A standby copy serves the portal on its machine and does nothing for the tablets.
   - Two copies therefore never number packages for the same tablet. When the panel sees two active copies (for example a reinstall with no role file), it shows an alert.
5. **Handover.** The control panel can hand the active role from one copy to another, which needs both copies on the same machine.
   - It is refused while a send is running (each send leaves a mark in `private/sending`), and between copies of different servers (different store key files).
   - The panel stops this copy's server first, and gives up if it cannot.
   - The old copy becomes standby first. If anything then fails, both copies are standby, so nothing sends twice, and either can take over.
   - The active copy's tablet states replace the other's whole, whatever the file sizes and clocks say. A pairing removed on the active copy is removed on the other too.
   - The published copy goes across whole only when the active copy has the newer release, so files of two releases never mix.
   - **Published data (CR-2026-411).** Publishing still goes to GitHub and is copied to the server it was made from (ADR-0027, D1), on an active or a standby copy alike; another copy gets it at its next sync, when it is online. A handover brings it across at once, online or not: the active copy's vault and data folders (the ones the server hands out, without `lib`) go to the other copy, compared by content and not by clocks, and what is replaced there is kept under `backups\handover-<time>`. The vault's number says which is later: a later vault on the other copy is never replaced by an older one. Nothing is removed. When the two vaults are the same, only files that are new or later on the active copy go across. This runs before the roles change, so a failure leaves the old copy active.
   - **Source files (CR-2026-411).** Where both copies keep source files (the PC's `rawSource` folder, the drive's `raw\` folder), new and later files go from the active copy to the other at a handover. Nothing is removed and a later file there is not replaced. The drive's config no longer carries the PC's `rawSource`.
   - On the drive, «the main PC» is the copy it was prepared from, recognised by its id and not only by its path.
6. **Take over.** If the active copy is lost, stolen or broken, a standby copy can take the tablets over from its panel. Each tablet's package numbers jump ahead by 1000, past anything the lost copy can have sent, so the tablets accept what comes next. The lost copy must be prepared afresh («حدّث النسخة») before it is used again.
   - **When the other copy was not lost (CR-2026-412).** The panel refuses a take-over while the active copy is in sight (its drive plugged in and open, or the PC the drive came from) and says to hand over instead. If two copies do end up saying active, the panel shows «خلّي الهارد ده احتياطي» (or «خلّي الجهاز الأساسي احتياطي») beside the other one: the copy the panel runs from keeps the work, its package numbers move 1000 ahead again so the tablets accept it whatever the other sent, and the other becomes standby with nothing on it removed. It can then be updated or handed to as usual.
7. **Control panel.** The section «الهارد المحمول» does the following:
   - lists the drives with their BitLocker state and any copy on them;
   - prepares a drive (the drive password is asked twice);
   - makes a copy the active one;
   - ejects a drive, so BitLocker locks it.
8. **On the drive.** «Start TAX Lens» asks for the drive password, checks that it opens the secrets, and starts the server and the panel, then opens the platform itself in the browser beside the panel once the server answers (CR-2026-411). It refuses to start while another TAX Lens server holds the ports on that machine. «Stop TAX Lens» stops this copy's server (the one whose process id its logs recorded at start) and its panel, leaves another copy's server alone, and ejects the drive.

## Consequences
- **Protection.** Without the BitLocker password or the recovery key, the drive shows nothing: no file names, no data, no server files. Without the drive password, the tablet secrets stay locked even on an unlocked drive.
- **Exposure while open.** While the drive is open on a machine, that machine and whoever uses it see everything on it. The drive goes only into the owner's own machines, and «Stop TAX Lens» locks it again. Windows' «unlock automatically on this PC» must stay off.
- **Recovery.** A forgotten BitLocker password, with the recovery key lost, loses the drive. A forgotten drive password leaves the PC's own copy working through Windows protection, and the drive can be prepared again from the PC.
- **Two copies to keep.** Only the active copy is current for the tablets. Handing over moves the active role and, with it, what was published and the new source files (CR-2026-411); taking over is for a lost active copy only. Source files added on a standby drive do not come back by themselves: only a handover from the drive carries them.
- **Environment.** The drive password is in the environment of the drive's server, its panel and the programs they start. Other programs running under the same Windows account could read it. That is the same boundary as ADR-0034.
- **Not covered.** Android and iOS cannot run the drive. The internet link (Tailscale) stays with the main PC.

## Alternatives considered
- **VeraCrypt:** free and stronger in some respects, but it needs installing with administrator rights on every machine. Rejected for BitLocker To Go, which every Windows 10 and 11 machine opens without installing anything.
- **Re-pairing the tablets on every machine:** each pairing needs the cable and a code. Rejected: the second lock on the same store key keeps the tablets as they are.
- **Both copies active, with the tablets choosing:** the tablet app would need a new version (no APK now), and two senders would collide on package numbers. Rejected for a single active copy.
- **The drive password kept on the drive or in a file next to the launcher:** that would undo the lock. Rejected.
