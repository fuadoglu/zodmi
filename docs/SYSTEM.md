# System and API contract

## Architecture baseline

Follow [DECISIONS.md](DECISIONS.md) for selected libraries, native feasibility gates and session rules. The baseline is a TypeScript monorepo, React/Vite client shared with Telegram Mini App, Capacitor shells for iOS and Android, Hono/Workers API and D1 relational storage. Use static delivery for public assets. Build the first implementation against local bindings. Pin actual supported package versions and commit one lockfile at M1. Generate readings with deterministic rules and locale grammars.

Suggested boundaries: apps/web, apps/api, apps/mobile, packages/domain, packages/contracts, packages/content-tools. Telegram webhook can live in the API; avoid an extra runtime until needed.

## Identity and persistence

Use an opaque account ID from verified session state. Account switching and pairing follow DECISIONS.md; independently populated accounts are never silently merged. Allow guest entry, then optional account linking for cross-platform use. Bind a new device only with proof of possession on the existing account. Consume short-lived, single-use linking codes atomically. Validate Telegram initData on the server, including freshness. Do not match people by name or DOB. Handle revoked sessions, unlinking, contact deletion and account deletion, including notification destinations. Only the owner can access saved contacts.

| Entity | Identity or constraint | Purpose |
| --- | --- | --- |
| Account / external identity / session | Unique provider + subject; hashed session token | Profile, locale, IANA timezone, consent |
| Contact | Account + immutable contact ID | Nickname, birth date, optional relation |
| Grammar pack / localized reading | Versioned rules and lexicon; unique plan + kind + locale | Cache validated private render before ad |
| Daily plan | Unique account + scope + subject + local day | One semantic selection, shared across pair kinds |
| Reading | Unique plan + kind | References immutable generated renders; owner from plan |
| Ad attempt / reward receipt | Opaque attempt nonce; unique provider + transaction | Grant one scope once |
| Entitlement | Unique reading ID | Authorization across linked channels |
| Reminder preference / activity aggregate / dispatch | Unique account + local day for dispatch | Scheduling, deduplication and preference control |

Represent personal scope explicitly so NULL uniqueness cannot produce duplicates. For pairs enforce same-account contact ownership with database constraints. On conflicts retrieve the winning plan. Historical plan and local-day keys remain immutable when a timezone or profile changes. Pin algorithm and context snapshots so DOB and relationship edits cannot change the content already promised that day. Deletion cascades through private derived rows. Content versions used by an existing plan must remain renderable.

## HTTP boundaries (v1)

Authenticate all personal endpoints. Whitelist returned fields. Use the [reading response schema](../contracts/reading-response.schema.json) and its [fixtures](../fixtures/readings.json).

| Endpoint | Input | Behavior |
| --- | --- | --- |
| POST /v1/session/guest | Client bootstrap | Issue an opaque session |
| PATCH /v1/me | Profile, locale, timezone | Validate ISO date and supported locale |
| POST /v1/contacts | Person fields | Return stable ID |
| PATCH or DELETE /v1/contacts/{id} | Owner-scoped changes | Preserve rights on edits, purge private dependent data on delete |
| POST /v1/readings | kind, optional contactId, locale | Get or create today's plan, return teaser and entitlement state |
| GET /v1/readings/{id}?locale=… | Reading identifier | Same pinned plan and variant; body only if unlocked |
| POST /v1/readings/{id}/ad-attempts | Registered channel | Return scoped attempt or existing entitlement |
| POST or GET /v1/rewards/{provider} | Provider-specific signed callback | Verify original bytes, signature/key, placement, reward and binding before grant |
| PUT /v1/me/reminder | Enabled, fixed/adaptive, local window, chosen channel | Persist consent and recompute due time |
| DELETE /v1/me | Confirmed account session | Delete private data and revoke destinations |

The client may express locale preference; the server validates activation and returns the effective locale. No account ownership input from the client. Use 400 for invalid input, 401 for absent session, 404 for inaccessible objects, 429 with backoff for limits. Do not expose secrets in URLs. Private reads use private/no-store caching. Cookie-backed web mutations need origin and CSRF protection. Provider routes use provider verification independently of app sessions.

## Reward state machine

Locked → attempt issued → awaiting provider → unlocked. Closing, skipping, no fill and an unverified client completion leave the reading locked. If confirmation is pending, poll the existing reading with bounded backoff and restore on next open. Handle delayed evidence according to the bound event time, placement and original reading even after midnight. A receipt, matched attempt and entitlement are committed in one atomic transaction/batch. Duplicate callbacks succeed idempotently; conflicting reuse never unlocks another object.

Native adapters should use mobile rewarded inventory with verified server evidence. Web and Telegram Mini App require a provider supporting the intended environment and a verifiable grant. A client-only rewarded event cannot be upgraded to an authenticated receipt. If no suitable web provider is contracted, expose honest unavailability and support previously earned cross-platform entitlements. Telegram bot chat sends a Mini App entry point. Never substitute subscriptions or paid credits.

Use D1 batch semantics documented in DECISIONS.md. Interactive BEGIN/COMMIT statements are not the transaction interface. Conditional inserts and ownership predicates must make a duplicate receipt incapable of granting an unrelated entitlement. Verify this at the local D1 boundary with concurrent requests.
