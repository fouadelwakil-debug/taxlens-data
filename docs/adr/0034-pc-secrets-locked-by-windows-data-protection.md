# ADR-0034: The tablets' pairing keys and mailbox passwords are kept locked on the PC

- **Status:** Accepted
- **Date:** 2026-12-15
- **Deciders:** Fouad El Wakil (owner)
- **Related:** ADR-0030, ADR-0031, RISK-40, RISK-42, CR-2026-402

## Context
Each paired tablet (ADR-0030, ADR-0031) has two files on the PC, in `private\tablet\<id>\`: `pair.json` holds the random pairing key that seals every package, and `mail.json` holds the tablet's mailbox and its Google app password. Until now both were plain JSON in the Windows user folder. Anyone who got a copy of that folder could read every tablet's key and mailbox password: a backup taken elsewhere, a synced folder, a disk taken out of the machine, or another Windows account on the same PC with access to the folder. The tablet map listed this as proposal 6. On 15 Dec 2026 the owner chose to do it: «قفل الاسرار الاول».

## Decision
On the PC, `pair.json` and `mail.json` are written locked. A random 32-byte store key encrypts them with AES-256-GCM, and the folder and file name are bound in as associated data, so a file moved to another tablet's folder does not open. The store key is kept in `private\store-key.dpapi`, protected by Windows data protection (DPAPI, CurrentUser scope, with a fixed entropy string). The new module `server/secret-lock.js` calls DPAPI through Windows PowerShell 5.1, which is part of Windows 10 and 11. The store key goes to PowerShell on standard input, never on the command line, and nothing new is installed.
- The store key file is created only if it is absent (hard link, or exclusive create on a disk without links), and every process uses the key on disk, so the control panel and the server's round starting together end with one key. A missing store key is never replaced while locked files exist.
- Existing plain files are read as they are, then written back locked the first time they are read. Tablets do not need to be paired again.
- When DPAPI is expected but fails, pairing refuses (`lock-failed`) and removes the new tablet folder rather than write the password in the clear.
- A pairing that does not open shows on its card in the control panel. When Windows protection itself does not open (for the moment or for good) the card says to wait and not unpair; only when the key works and the file still does not open does it advise unpairing and pairing again. A line under «التابلتات» says whether the lock works.
- On the tablet nothing changes. The app keeps its one pairing in its private storage, as before, and there is no DPAPI there.
- Off Windows (tests on Linux) the files stay as they were. Tests stand in for DPAPI with `TL_LOCK_TEST`.
- `node secret-lock.js --check` proves the lock on a machine with a throwaway value.

## Consequences
- A copy of `private\` read under another Windows account or on another machine gives neither a pairing key nor a mailbox password.
- It does not protect against a program running under the owner's own Windows account: DPAPI opens for that account by design. Disk encryption (BitLocker or Device Encryption) and a Windows password remain the owner's side of the protection.
- The keys now depend on the Windows account. If the account is deleted, or its password is reset from outside instead of changed by the owner, DPAPI cannot open the store key. Every tablet must then be unpaired and paired again (a new app password in each Google account is the safe way). The runbook says so.
- Where PowerShell runs in Constrained Language Mode (AppLocker, WDAC), `Add-Type` is refused: the lock cannot work, existing pairings stay plain and new pairings are refused. `--check` shows it.
- Each tablet round runs in its own process, and the first read in each process starts PowerShell once, which takes about a second.
- The next APK carries `secret-lock.js`, because `tablet-pack.js` requires it. On the tablet it chooses no lock.

## Alternatives considered
- **A native DPAPI module for Node (for example a compiled addon):** a new third-party dependency with build tools on the PC. Rejected: PowerShell is already on every Windows machine.
- **A password typed when the server starts:** the server starts by itself and the control panel has no password. Rejected: unattended restarts would stop.
- **Windows Credential Manager for each secret:** also tied to the account, but each read and write is a separate PowerShell or native call, and the files would still have to say which entry holds what. Rejected as more moving parts for the same protection.
- **Disk encryption only:** it protects a disk taken out of the machine, not a copied folder or another account on the same PC. Kept as advice beside this decision, not instead of it.
