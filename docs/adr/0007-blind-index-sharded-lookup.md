# ADR-0007: Blind-index sharded record lookup

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
Users need to look up a single registration (`simp`) without downloading or exposing every record.

## Decision
Compute `HMAC-SHA256(key, "simpx:"+registrationNo)`. The first byte mod 64 picks one of 64 shards (`simpx/00..63.json`, gzip then AES-GCM). The base64url prefix (22 chars) is the record id inside the shard.

## Consequences
**Positive.** Only about 1/64 of data is downloaded per lookup. Record ids reveal nothing without the key.

**Negative / risks.** Anyone with the platform key can enumerate by guessing registration numbers. Shard size grows with records.

## Alternatives considered
Full download (too large). Server search (no server).
