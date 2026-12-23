# ADR-0028: A local control panel for the internal server

- **Status:** Accepted · built and delivered to the owner's PC 2026-12-13 (CR-2026-379); first run on Windows is the owner's · **amended 2026-12-23 (CR-2026-462): the internet address out of the panel, the page redesigned**
- **Date:** 2026-12-13
- **Deciders:** Owner («هو انا اقدر ابني صفحة مربوطه بالوظائف بتاعه السيرفر… كانها صفحة ادمن للسيرفر», «عاوزك كخبير ادمن لسيرفرات تصممها… اقدر اشغله منها», «واعمل صفحة الادمن دلوقتي», 2026-12-13)
- **Related:** ADR-0027, RISK-36, RISK-37, RISK-38, CR-2026-379; preview canvas «لوحة تحكم سيرفر TAX Lens»

## Context
The internal server (ADR-0027) is run with one-click `.cmd` files: start, stop, sync, activate, Funnel on and off. The owner wants one page on his PC that shows the server's state and runs these, including starting the server when it is stopped. A page that gives orders to the machine is a new trust boundary: the server is reachable from the internet, and the panel must never be.

## Decision
- **A second, separate program** (`server/control.js`, Node.js standard library only) with its own page (`server/control.html`). It is **additive**: it does not replace the way the server is started (`run-hidden.vbs` → `run-server.cmd` keep-alive loop, Startup folder). If the panel stops or is wrong, the platform keeps running and every `.cmd` file keeps working.
- **This machine only.** It listens on `127.0.0.1` and its own port (8788, `controlPort`), never the port that Tailscale Funnel forwards. Every request must name `127.0.0.1:8788` or `localhost:8788` as host, arrive over the loopback, and carry no proxy header; anything else gets 403.
- **No new password** (owner's standing decision). The desktop icon runs `control.js --open`, which writes a random one-time ticket into `private\control-ticket` and opens the browser at `http://127.0.0.1:8788/#t=<ticket>` (after the `#`, so it is never sent in a request line or logged). The page hands the ticket in and removes it from the address. A ticket works once, right or wrong, and for two minutes. The session is an HttpOnly, SameSite=Strict cookie, 12 hours, kept in memory only.
- **Another page cannot drive it.** Cookies are not separated by port, so the platform's own page on `127.0.0.1:8787` is same-site. Every change therefore needs, besides the cookie, the panel's own `Origin` and a custom header (`X-TL-Control`), and the panel sends no CORS headers; reads need the cookie and are blocked by the browser for other origins.
- **A fixed list of actions**, chosen by name, with no parameter from the page reaching a command line: start, stop, restart (also «sign everyone out», since the server keeps sessions in memory), sync now, activate the release waiting in `incoming\`, manual backup, Funnel on / off, emergency lock (restart + Funnel off), start-with-Windows on / off, automatic sync on / off (saved in `config.json`, applied at the next server start), open the logs / backups / incoming folder. No file browsing, no free command.
- **It never stops a process that is not the server:** before stopping, the process on the server's port must be `node.exe` (on Windows) or carry `taxlens-server.js` (elsewhere).
- **Funnel needs an administrator console on Windows** (Tailscale's documentation). The panel does not run elevated: it asks Windows to run the existing `6-funnel.cmd` / `7-funnel-off.cmd` elevated, so Windows shows its own yes/no question each time.
- **What it shows:** server up or down, sign-in gate, version here against the published one, Funnel state and address, backups, and today's activity read from the server's own log (counts and event types; no user id, no contents). Its own record of every action is in `logs\control-YYYY-MM-DD.log`. Since CR-2026-393 it also shows times: when the server started and how often it does its rounds (from `logs\server-started.json`, written by the server on start), when each job started and how long the last good run took, each tablet's last round, the tablet rounds and the server's start as events, and its own orders of this run (in memory). These are read-only additions to the same state answer: no new route and no new action.
- The page asks no outside address (system fonts, one file) and is served with a per-response nonce content policy (`default-src 'none'`).
- It never reads a password, a platform key or the signing key, and holds no secret of the platform.

## Consequences
**Positive.** One page instead of seven files; the server can be started from it; an emergency lock in one place; a refused or failed action says why.
**Negative / risks.** One more program on the PC that can stop the platform (RISK-38). Anyone who can run programs as the owner's Windows user can open it, as they can already run the `.cmd` files. A restart signs every user out. Left for a later stage, each with its own decision: going back to an earlier release (works against the downgrade protection of ADR-0023), restoring a backup from the page, a second disk for backups, a live count of signed-in users (needs a change in the server).

## Alternatives considered
- The panel inside the platform's admin screen: rejected, it would put machine control behind the internet address and a password.
- The panel as the server's supervisor (it starts the server as its child): rejected for now, it would replace a start-up chain that is live for users; the additive form has no effect on the platform if the panel fails.
- A password or PIN for the panel: rejected by the owner's standing decision; the ticket from the desktop icon gives the same boundary (the owner's Windows session).

## Amendment 2026-12-23: the internet address out of the panel, a work screen first (CR-2026-462)
- **Owner:** «انا عاوز اعمل اعادة تصميم بالكامل للوحة»; design «تمام», look «موافق» (23 December 2026).
- **Actions.** Funnel on / off are gone, and with them the elevated run of `6-funnel.cmd` / `7-funnel-off.cmd` and every call of the Tailscale program. An order by either name is refused like any unknown one. The emergency lock restarts the server (everyone is signed out) and closes the office-network door (ADR-0041); when the setting cannot be written it answers that the door is still open. All other actions, and the questions before them, are as they were.
- **Unchanged protection.** Host, loopback and proxy-header checks (`tailscale-funnel-request` included), the one-time ticket, the cookie, the panel's own `Origin` and header, the page policy, the record of every action.
- **The page.** One sentence says the state of the whole system and offers at most one button; each state is worked out in one place, so two parts of the page cannot disagree, and the sentence is never calmer than a row under it. A tablet is green only when it answered well and lacks neither the platform nor the data. Colour marks a state and nothing else, and each state also has its own shape.
- **The live scene** is a page of its own; its library (600 KB) is asked for from the panel only when that page opens. This replaces the owner's earlier choice of the scene as the first page (CR-2026-408).
- **Consequence.** The panel no longer shows whether Tailscale Funnel is on. The owner withdrew it (ADR-0027, amendment of 2026-12-21); if it was ever left on, `7-funnel-off.cmd` closes it.
