# ADR-0043: Chat and Media Monitoring belong to the owner, who opens them per user

- **Status:** Accepted · built 2026-12-22 (CR-2026-460)
- **Date:** 2026-12-22
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0021 (chat sign-in), ADR-0025 (monitoring key; its decision 4 is superseded here), ADR-0040 (personal signing keys), RISK-12

## Context
Chat was open to every user unless switched off, and any administrator saw all of Monitoring. The chat server also let anyone who held Transactions or Facilitation read monitoring items directly (accepted on 12 December, ADR-0025). On 22 December the owner asked for both to be a right that he alone has, closed for everyone else, which he can open from the platform settings.

The same day a users publish was made while the chat was not connected. That drops the chat profile (`cx`) of each changed user, and the box key that makes a new one is handed only to an administrator already signed in to the chat. The owner had lost his own profile, so he could not sign in to repair it. His last good profile could not be used either: the edit had also given him a new chat secret.

## Decision
1. **Closed by default, opened by the owner.** Chat needs `grant_chat`; Monitoring needs its key (`mon`), with topics from the systems held or granted. Neither comes from a group or from being an administrator. The owner's account has both always.
2. **The server decides.** `provision` gives a user with neither right no session at all and marks the member inactive. `mon_can` reads `mon_plats` only. The app hides both as well, but does not carry the rule.
3. **One card in «إدارة المنصة»** (since CR-2026-468 the row «المحادثات والرصد الإعلامي» in «الإعدادات»), shown to the owner only, with two switches per user. Changes wait for «نشر التغييرات». After the publish the owner's session writes the new state to the chat server, so closing someone takes effect at once. An edit by another administrator keeps the two rights as last published.
4. **The owner can always get back in.** If the server refuses his chat secret, the app signs `tl-chat-owner:v1 | name | SHA-256(secret) | time | systems` with the personal signing key in his bundle (ADR-0040). The server checks it against the administrators' public keys in the published vault, for the owner's account only and for five minutes.
5. **The cause is closed.** Editing a user keeps his chat and server secrets unless the password changes. Publishing without the chat stops once and says what it would cost. Missing profiles show as something to publish once the chat is connected.
6. The owner's PC server address (`127.0.0.1:8787`, `localhost:8787`) is accepted by `provision`.

## Consequences
**Positive.** A closed user cannot read chat or monitoring even by calling the server directly. This ends the exception accepted in ADR-0025.

**Negative.**
- Every user who had chat lost it on 22 December until the owner opens it. Messages, tasks and monitoring items were not deleted.
- The server names one account (`fouad`) as the owner. Moving ownership means changing `provision` and the app.
- On the office network address (ADR-0041) and on tablets the chat still does not sign in; those addresses are not in the list.

**Residual.** An administrator's signing key is accepted as the owner's proof. An administrator can already open the user directory, so this adds no power he did not have. An administrator to whom the owner opens chat can write to the members table of the chat server.

## Alternatives considered
- **Hide the buttons only.** Rejected: a hidden button is not a permission (rule 2).
- **Let the owner in with his last good profile from the vault history.** Built first and replaced: the profile holds the hash of a secret he no longer has.
- **Keep the box key in the admin-sealed vault.** Rejected: one more long-lived key at rest, for a case the signature covers.
