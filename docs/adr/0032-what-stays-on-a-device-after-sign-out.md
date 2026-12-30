# ADR-0032: What stays on a device after sign-out

- **Status:** Accepted · built 2026-12-14 (CR-2026-390)
- **Date:** 2026-12-14
- **Deciders:** Owner («تذكرني في شاشة التسجيل لما بعلم عليها مش بيحفظ البيانات», exits with «تسجيل الخروج» on the tablet and the PC; asked what should stay, chose «الاسم + البصمة»)
- **Related:** ADR-0022 (biometric sign-in; this record replaces its choice on sign-out), ADR-0031 (fingerprint in the tablet app), FR-AUTH-05, FR-AUTH-16, FR-AUTH-22, RISK-32, RISK-41

## Context
«تسجيل الخروج» deleted everything remembered on the device: the remembered password and, with it, fingerprint sign-in (ADR-0022 considered keeping the record for biometric users and declined it for shared computers). In daily use on the owner's PC and tablets this read as «تذكرني» not working: every sign-out asked for the name and password again and fingerprint sign-in had to be turned on again.

## Decision
- After «تسجيل الخروج» the **user name stays** on the sign-in screen with «تذكرني» ticked.
- When **fingerprint sign-in is on**, its record stays and is marked signed-out: the sign-in screen shows the fingerprint button, does not ask by itself right after the sign-out, and nothing but the device's own check opens it. Where that check is not available the record is reduced to the name.
- A password remembered **without** a fingerprint is deleted on sign-out, as before: there is no «متابعة كـ» after a sign-out.
- Unchanged: closing the app or the browser without signing out keeps «تذكرني» as it was; a wrong or changed password deletes the record; an account changed by the admin loses its remembered password (the name now stays); unticking «تذكرني» and signing in deletes everything; «إيقاف الدخول بالبصمة» deletes everything and is now the way to remove fingerprint sign-in from a device.
- Storage is unchanged (ADR-0022): the password under a non-extractable key of that browser, in that browser only.

## Consequences
**Positive.** Sign-out no longer costs the user their fingerprint sign-in or their name; «تذكرني» behaves the way phone apps do.
**Negative / risks.** On a device where fingerprint sign-in is on, the encrypted record now outlives a sign-out, so RISK-32's residual (the check is a gate made by the page; someone with the unlocked browser profile and developer tools can skip it) holds after sign-out too. On a shared computer a user should turn fingerprint sign-in off rather than only sign out; the account menu says which state it is in. The user name stays visible on the sign-in screen of that device.

**Amendment (CR-2026-474).** The sealed picture packages of the filmed stories (Cache API, `tl-film`, 25 to 46 MB for each film that was opened) also stay after a sign-out. They hold no figure and cannot be opened without the key that lies in the platform's data (ADR-0046).

## Alternatives considered
- Keep everything, with «متابعة كـ» after sign-out: anyone holding the open device would get in; declined by the owner.
- Leave as it was: the owner's report is that it does not serve daily use.
- Keep the name only, never the fingerprint record: fingerprint users would still re-enrol after every sign-out.
