# Product and technology decisions

Revision 2 · 2026-12-04. These are implementation defaults selected for this product, subject to measured feasibility. A decision is not evidence that the integration already works. Record new evidence in docs/STATUS.md.

| Area | Decision | Reason and condition |
| --- | --- | --- |
| UI | React + TypeScript + Vite, plain CSS variables and a small set of app-owned components | Explicit render state and testable screen composition. Use the same interface in web, Mini App and native containers. Avoid introducing a second component system for three core reading screens. |
| Native | Capacitor, official Filesystem/Share and Push plugins, an isolated rewarded-ad bridge | Best initial fit for sharing web UI. Confirm plugin-major compatibility, test inventory and actual file sharing on both native platforms at M0. |
| Alternative if native feasibility fails | Revisit Expo/React Native for native clients while retaining API, content contracts and domain logic | A specific unsupported bridge or failed device performance test is grounds for this change. Compare the actual cost before rewriting UI. |
| API | Hono on Cloudflare Workers with runtime Zod validation | Small TypeScript API and standard request boundaries. Emit the versioned response schema from the chosen runtime definitions during M1 to avoid two drifting contracts. |
| Database | D1 prepared SQL, explicit SQL migrations, unique constraints and D1 batch for atomic writes | Low idle cost and direct ownership predicates. Do not use a generic ORM transaction abstraction that assumes interactive transactions. |
| Storage | D1 for private account state and initial content, static delivery for public UI assets | Keep whole private packs off public URLs. Add private R2 storage only after measured content size or import requirements justify it. |
| Background work | One scheduled Worker and a due-time index | Do not create one schedule per user. Add a queue when measured throughput, retries or provider isolation requires it. |
| UI state | Local component state, small account/session context, TanStack Query for private requests | One client data cache per account. Clear on account switch, logout and deletion. Exclude private endpoints from service-worker caches. |
| Localization | i18next resources, Intl formatting and explicit script-aware fonts | Proposed 32 locales are in config/locales.json. Locale activation requires full copy coverage and review. |
| Sharing | Canvas or equivalent local renderer with loaded bundled fonts, Capacitor file export or Web Share files | Native implementation writes a temporary PNG to the shareable cache directory. Fallback is save image. Never fall back to copy text. |
| Tests | Vitest for domain and API cases, local Workers/D1 integration tests, Playwright normal-entry E2E | Add device evidence for native share, ads and push. Node-only canvas or DOM mocks establish limited correctness. |
| Workspace | pnpm workspace, one lockfile, Node active LTS compatible with selected tooling | During M0 choose and pin actual compatible versions. “Latest” dependencies are not a reproducible specification. |

## Identity and scope defaults

Guest entry is enough to start. A guest session is a real opaque account scoped on the server. The web uses a secure HttpOnly cookie with explicit same-site/origin rules. Native sessions use secure platform storage behind the session adapter. Mini App login uses verified, fresh Telegram initData; an existing account must authorize attaching that identity.

Linking a second device starts a short-lived pairing request. The authenticated existing device approves it, the destination consumes a one-time completion credential and receives its own revocable session. Account linking does not silently merge an independently populated guest account. Show an explicit account switch, retain the old identity until the user deletes it, and flush private UI caches. Explain that clearing guest credentials before linking removes the device's recovery path.

The account timezone is an IANA zone, never an unvalidated date supplied by the client. Automatic device-zone changes are proposed and confirmed or accepted under a saved preference. Earlier readings retain their original day. A changed timezone can create a different local-day key, so globally rate-limit rapid zone changes and reward attempts without rewriting previous entitlements. Account DOB and relation edits affect the next unpinned day, keeping already promised texts and current-day rights intact.

## Early feasibility results to obtain

- Native test-ad display, original custom_data nonce, verification evidence, cancel and restore.
- PNG on a real iPhone and Android, correct file type/dimensions, share cancellation and low-memory behavior.
- Native push registration and provider credential shape; persistent session behavior after app restart.
- Web/Mini App rewarded inventory, verified grant capability, eligible countries and SDK environment support.
- One representative RTL UI, one CJK export and text expansion on the proposed interface.

A missing signing machine or provider account leaves the relevant evidence pending; continue independent local work. Do not claim parity or launch-readiness for an unverified channel. Core native requirements need supported adapters or a revised native decision before extensive platform buildout.

## Provider choices

Use AdMob rewarded inventory as the native candidate with verified server callbacks. Verify whether the selected bridge supports its exact custom_data and signature flow before choosing that bridge. Web and Mini App have no accepted provider yet. Record evaluated providers, dated official docs, server verification mechanism and the operator's approved placement IDs. A Google Publisher Tag rewarded event proves the browser observed an event; it does not by itself meet this repository's server-verified entitlement design.

Push targets are APNs for iOS, FCM for Android, standards-based Web Push for supported browsers and bot messages for opted-in Telegram destinations. Choose one primary reminder channel per account. Preserve destination-type-specific tokens and delivery behavior.

## Source notes checked 2026-12-04

- Capacitor runtime and plugin boundary · https://capacitorjs.com/docs
- Share support and Android cache-file rules · https://capacitorjs.com/docs/apis/share
- Native push configuration · https://capacitorjs.com/docs/apis/push-notifications
- D1 prepared statements and atomic batches · https://developers.cloudflare.com/d1/worker-api/d1-database/
- AdMob callback verification · https://developers.google.com/admob/android/ssv
- GPT web rewarded events and supported-page restrictions · https://developers.google.com/publisher-tag/samples/display-rewarded-ad
- Telegram Mini App validation · https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app

## Reading generation

Use the compositional planner and on-demand writer specified in [CONTENT.md](CONTENT.md). Serve teasers locally from pinned meaning and locale grammar. Prepare and validate the private body on unlock intent before starting an ad. Vendor selection depends on pilot quality, latency and measured unit cost.
