# ADR-0008: Supabase for real-time features only

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
Chat, tasks, announcements and media monitoring need shared, writable, near-real-time state, which static files cannot provide.

## Decision
Use one Supabase project for chat tables, `monitor_items`, and edge functions (`provision`, `monitor_ingest`). Users get Supabase sessions provisioned from their TAX Lens credentials. Tax data stays in the encrypted vault.

## Consequences
**Positive.** Real-time features without running a server.

**Negative / risks.** A second trust boundary with its own auth and row-level security, which must be reviewed separately. Content shared to chat ("📎 send to chat") leaves the encrypted vault. <!-- VERIFY RLS policies -->

## Alternatives considered
Firebase (similar). Self-hosted (rejected).
