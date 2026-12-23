# ADR-0041: The platform on the office network, over HTTPS with a certificate made on the PC

- **Status:** Accepted (owner: «عنوان جوه الشبكة», 20 December 2026)
- **Date:** 2026-12-20
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0027 (internal server on the owner's machine), ADR-0028 (control panel), ADR-0034 (PC secrets locked), ADR-0035 (portable drive), ADR-0038 (pairing over the office network), RISK-50, CR-2026-433

## Context
The internal server listens on `127.0.0.1` only (ADR-0027). Other people reach it through the Tailscale address, which passes over the internet. The owner wants colleagues on the same office network to open the platform from the PC directly, with nothing leaving the building and with no change by the IT team.

A plain port on the network would not work: the platform decrypts its data in the browser, and browsers allow that (Web Crypto) only on a secure address. `http://<the PC's address>` is not one. So the door has to be HTTPS, and HTTPS needs a certificate.

## Decision
1. **A second door, off by default.** With `"lan": true` in `server\config.json` the same server also answers on the office network over HTTPS, port 8443 (`lanPort`). The first door (`127.0.0.1:8787`) does not change, and the server still refuses any other `host`.
2. **Private addresses only.** The door is bound to each of the PC's addresses in 10/8, 172.16/12 and 192.168/16, one listener per address, never to every interface. A Tailscale address (100.64/10) or a public one does not get it. The addresses are looked at every minute: a new one is opened, one that went away is closed.
3. **Treated as outside.** Every request through this door is "from the network" whatever its `Host` line or forwarding headers say: with no sign-in gate it gets 503 and nothing else; with the gate, every data file needs a session, as through the internet address. The caller's address for the sign-in limits is the connection's own address, never a header.
4. **The certificate is made on the PC.** ECDSA P-256, self-signed, valid 397 days, for the PC's name and its private addresses, marked as a server's certificate and not an authority (it can vouch for nothing else). It is made again when an address is not in it or 30 days before its end. Its private key is kept in `private\lan-cert.json`, locked by Windows data protection like the PC's other secrets (ADR-0034). Standard library only: no outside tool, service or authority.
5. **The owner opens and closes it from the panel.** «الوصول والأمان» → «شبكة المكتب» (or the row on the panel's first page): «افتح الباب» asks first, writes the switch and restarts the server; the row then shows the address to give out and the first characters of the certificate's fingerprint. «اقفل الباب» closes it the same way. The emergency lock closes it too. The panel itself (8788) is never on this door.
6. **Never on a read-only copy** (the tablet), and a copy on the drive opens it only on the machine it runs on, with a certificate of its own.

## Consequences
- Colleagues on the same network open `https://<the PC's address>:8443/` and sign in with their own accounts. Nothing passes over the internet.
- **A warning on each device, once.** The certificate is not issued by an authority the devices know, so the browser says the connection is not trusted until the user proceeds (or the certificate is added to the device's trusted list, which is IT's kind of work and not required). Until a device trusts it, the browser also refuses the offline helper (install as an app) on this address; the page itself works.
- **The address is the PC's network address.** If the network gives the PC another address, the address to give out changes and a new certificate is made, so devices are asked again.
- **Outside this design:** Windows may ask once to allow the server on private networks (an administrator's answer on that PC); a network that keeps devices apart (client isolation, common on guest Wi-Fi) or a firewall policy set by IT stops it, and only IT can change that.
- The sign-in screen is now reachable by any device on the office network (RISK-50). A user who proceeds past the warning without comparing the fingerprint could be shown another certificate by a device already on that network, and so an altered start page; comparing once, or trusting the certificate on the device, closes that.

## Alternatives considered
- **The existing Tailscale address.** Works today from any device with internet and needs no work; the owner chose to keep traffic inside the building.
- **A plain HTTP port.** The page opens but cannot decrypt (no secure address). Rejected.
- **A certificate from a public authority for a real name.** Needs a domain, DNS and renewal, or an outside service. Rejected: more parts, and the owner asked for nothing outside.
- **`tailscale serve` to the tailnet only.** Every device would need Tailscale installed and signed in. Rejected as IT's kind of work on each device.
- **Binding to every interface (0.0.0.0).** Would also answer on a Tailscale, VPN or public address. Rejected for private addresses only.
