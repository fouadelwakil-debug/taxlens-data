# ADR-0033: Payroll is given to users like any other platform

- **Status:** Accepted
- **Date:** 2026-12-14
- **Deciders:** Fouad El Wakil (owner)
- **Related:** FR-AUTH-10, RISK-03, CR-2026-395, CR-2026-313

## Context
CR-2026-313 wrote the payroll (`pay`) key only into the super administrator's bundle, and the unlock step also removed it from any other bundle. Payroll was closed to everyone else while its data and dashboard were prepared. On 14 Dec 2026 the owner asked to open payroll, and to choose himself which users see it.

## Decision
The payroll key is handled like the other platform keys. When the admin gives a user payroll on the users page and publishes users, the key is written into that user's bundle, and the platform appears for them. A user without payroll on the users page gets no payroll key. The unlock step no longer removes it.

## Amendment (CR-2026-404, 15 Dec 2026)
An independent review found that the decision did more than intended. A group with every platform («*») counted payroll as one of them, so its users and the users page's pre-ticks included payroll. Ticks saved before CR-2026-395 had done nothing, but they now gave the key at the next rebuild of a bundle (for example after rotating any platform's key). Since CR-2026-404, «*» does not include payroll, except for the super admin. Payroll goes to a user only when it is ticked for that user or named in the group. The users page names everyone else who holds payroll and can take it off them in the draft, so the owner decides before publishing.

## Consequences
- Who sees payroll is decided per user on the users page, with the same mechanism as every platform (one key per platform; permission is the key in the bundle).
- Existing bundles do not hold the payroll key. A user gets it only after the admin gives payroll and publishes users.
- A user given payroll keeps the key until the admin removes payroll and publishes users again; as with any platform, a removed key does not undo what the user already saw.
- The super-admin flag (`sa`) stays for the other grants it carries.

## Alternatives considered
- **Keep payroll for the super administrator only:** the state before; the owner asked to open it.
- **Hide the platform in the interface while giving the key:** rejected by the architecture rule that a permission is the key in the bundle, never only a hidden button.
