# ADR-0021: Chat sign-in without the password

- **Status:** Accepted (2026-12-11, owner's approval «ابدأ الإصلاحات بالكامل»)
- **Deciders:** Platform owner
- **Amended by:** ADR-0043 (the owner's signed sign-in when his profile is missing)
- **Related:** ADR-0003, ADR-0008, RISK-12, RISK-22, RISK-26, FR-AUTH-14, CR-2026-326

## Context
The security test of 11 Dec 2026 found that the chat sent the user's TAX Lens password to the Supabase function `provision`, which opened the user's whole bundle on the server to read the permitted platforms. The server therefore saw the password and, for an admin, the admin key and the publishing token. This broke the rule that the password never leaves the browser. The function was also an online guessing oracle: its five-try lockout lived in the memory of one server instance, and each try cost 600 000 PBKDF2 rounds of server time.

## Decision
1. Every user bundle carries a chat secret `cs`: 256 random bits, made by the admin when users are published and kept in the admin directory, so it stays the same across publishes.
2. Next to the bundle, `access.users[h].cx` holds the chat server's view of the user: `{ cv: SHA-256(cs), k: [platforms], a, x, name }`, encrypted with the box key. The box key is `HMAC(service-role key, "chatbox:v1")`: the server derives it, and an admin signed in to the chat fetches it (in memory only) when publishing users.
3. After sign-in the browser sends `{u, cs}`. The server opens `cx`, compares the hash of `cs` with `cv` in constant time, and issues the chat session. It never sees the password and never opens a bundle.
4. The password path stayed only until all users were published with `cs` and `cx` (done 2026-12-11), then it was removed from the function (CR-2026-332).
5. The chat refresh token is kept in memory only (CR-2026-327).

## Consequences
**Positive.** The password and the keys inside a bundle never reach Supabase. Guessing through the function is pointless (a 256-bit secret) and cheap for the server.
**Negative.** Publishing users needs the admin's chat session (to fetch the box key); without it, untouched users keep their entry and changed users cannot use the chat until the next publish. The permitted platforms reach the server as the admin published them, so trust in `vault.json` writers is the same as before.
**Residual.** Anyone who can derive the box key (holders of the service-role key) can read display names and platform lists in `cx`; that is the same party that runs the chat database.

## Alternatives considered
- **Keep the password, rate-limit in the database:** still hands the password and keys to the server.
- **Per-user public key and a signed challenge:** stronger against a compromised server, but needs a key pair per bundle and a challenge round trip; the secret-hash scheme already keeps the password and keys away from the server.
