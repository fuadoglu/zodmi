# Implementation plan

All milestones below are pending. The reference is a UX demonstration, not completion evidence. Use the [acceptance matrix](ACCEPTANCE.md) as the release checklist.

| Stage | Deliverable | Completion evidence |
| --- | --- | --- |
| M1 · Local vertical slice | Pin toolchain; workspace; local Worker/D1 migrations; guest session; AZ/TR/EN home, profile and one complete personal reading; explicit dev reward; persisted unlock after reload | Clean install + dev command; browser E2E through normal form and controls; response tests and two-account isolation; dev grant absent in production configuration |
| M2 · People, editor and content | Immutable contacts; person-first UI; paired daily plans and relationship variants; immutable content packs, review/import pipeline, versioned calendar | Both opening orders, independent unlocks, edit/delete, golden calendar cases, local-day rollover, repeat simulations and language switching |
| M3 · Delivery surfaces and image export | Capacitor iOS/Android shells, web, Telegram Mini App and signed bot entry; account linking; PNGs and file-share adapters | Real iOS/Android, web and Telegram staging results, accessibility and RTL checks; two-device entitlement restore |
| M4 · Rewarded ads | Staging native provider, applicable web/Mini App provider, receipt validation, replay protection, backoff, recovery, kill switch | Provider test evidence and idempotency/replay cases; no production mock paths; documented inventory limitations |
| M5 · Notifications | Opt-in, scheduling, adaptive/fixed modes, quiet hours, birthday and multi-channel deduplication | Unit tests with clock, timezone and DST; actual push to test device(s); failure and delayed delivery logs without personal data |
| M6 · Launch readiness | At least 30 reviewed languages, analytics, performance/cost measurement, privacy/deletion, production config, migration/rollback rehearsals and store artifacts | CI green, reviewed coverage report, signed staging builds, actual share and push evidence, owner-confirmed external setup |

## First Codex PR

Implement M1 only as a coherent end-to-end slice unless the owner asks for a broader scope. Include reproducible local boot and reset instructions, typed request/response objects, migrations, a small licensed authored pack and a minimal real browser smoke test. Reuse the approved design. Keep development access local/test-only. A placeholder root page, generated directories or isolated algorithm tests do not complete this milestone.

## External dependencies

Start locally with zero vendor credentials. Provider selection and verified reward capability for web/Telegram, publisher accounts and consent configuration, signing identities, push keys, verified domain, final locale roster and native editorial capacity are needed by their respective stages. Keep decisions and test evidence in the corresponding PR. Feature work independent of a missing provider continues.
