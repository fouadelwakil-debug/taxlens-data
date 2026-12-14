# ADR-0022: Biometric sign-in on the device

- **Status:** Accepted (2026-12-11, owner's request «عاوز اتيح الدخول بالبصمة زي اجهزة ابل» and go-ahead «نفذ التعديل»)
- **Deciders:** Platform owner
- **Related:** ADR-0003, FR-AUTH-01, FR-AUTH-05, FR-AUTH-16, RISK-32, CR-2026-338

## Context
TAX Lens has no server that could check a passkey: the password opens the user's bundle in the browser (FR-AUTH-01). Since the remember-me feature (FR-AUTH-05) the app could also ask for a fingerprint or a face before using the remembered password, but the feature was never written down, it needed «تذكرني» first, and its only button sat in a row that the current interface hides. The owner asked for biometric sign-in that works like a phone app: offered plainly, and asked for by the sign-in screen itself.

## Decision
1. **Storage is unchanged.** Biometric sign-in is the remember-me record plus a credential id: the password under a non-extractable AES-GCM key in IndexedDB (`tl_remember`), the user's `rev`, and the id of a WebAuthn credential made on the device's own authenticator with user verification required. Nothing is sent to any server and no key material leaves the device.
2. **Offer.** After a sign-in with a typed password, on a device whose authenticator can verify the user, the app asks once whether to turn biometric sign-in on, with or without «تذكرني». «مش دلوقتي» postpones the question for 30 days. The account menu carries the same entry at any time.
3. **The typed password.** For that question the password typed in the form is held in memory for at most three minutes and dropped on an answer, on leaving the page, or when the time passes. It is written to the device only if the user turns biometric sign-in on. From the account menu the user types the password again and it is checked against the bundle.
4. **Sign-in screen.** When the record carries a credential id the screen shows the biometric button first and asks for the biometric by itself once, unless the session ended by the idle timer. A refusal, or a browser that wants a tap first, leaves the button and shows nothing; a refusal after the user pressed the button shows a message. The password fields stay usable.
5. **Turning off.** The account menu turns it off and removes the whole record. Sign-out, a wrong or changed password and an admin change remove it as before (FR-AUTH-05).

## Consequences
**Positive.** One touch to sign in on a personal device; the feature is visible, documented and can be turned off; no new service, host or key.
**Negative.** The biometric is a check made by the page, not a cryptographic lock: the remembered password can be opened by any code that runs in the app's origin on that browser profile, and by someone who has the unlocked profile and developer tools (RISK-32). This is the same exposure as remember-me, now for more users, since the offer no longer needs «تذكرني».
**Limits.** Works on https only and only where the browser reports a user-verifying platform authenticator; some browsers will not ask without a tap, so the button stays.

## Alternatives considered
- **Bind the record to the authenticator (WebAuthn PRF):** the wrapping key would come from the authenticator, so the record could not be opened without the biometric. Stronger, but not available on every device and browser the users have, and it needs a second code path to test on real devices. Kept on the roadmap for devices that support it.
- **Passkeys checked by a server:** there is no sign-in server, and adding one would change the trust model (ADR-0003).
- **Keep the record after sign-out for biometric users:** closer to phone apps, but it would weaken the meaning of sign-out on shared computers. *Adopted later by the owner's decision: see ADR-0032 (CR-2026-390).*
