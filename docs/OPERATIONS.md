# Reminders, cost and release operations

## Reminder algorithm

Default to off. After the first reading, offer local time and fixed/adaptive mode. Store the delivery channel, user-selected quiet hours, timezone and opt-in. Initial baseline uses the preferred local time. An established user may choose fixed mode or turn reminders off at any point.

Start adaptive estimation after four distinct past days of organic opens. Use a rolling 42-day window, 14-day half-life, 15-minute candidate slots and separate weekday/weekend weights. Normalize sessions so a burst counts at most as one day. Suggested target is 10 minutes before likely use with about a 50-minute smoothing window. These are tunable defaults. Preserve local quiet time, bound day-to-day drift to 30 minutes and reschedule when zone changes. Treat notification taps as a separate source. Do not interpret ad failures as user preference.

For an already read personal card, suppress its generic reminder. Birthday greeting takes the day's one delivery; it remains free in-app. Define and test a Feb 29 birthday policy before scheduling it in non-leap years. Aggregate ignored reminders only where observation is reliable; reduce cadence after repeated ignores. Avoid partner details in lock-screen messages. Due-index lookup, leases, per-day unique dispatch keys and provider IDs control duplicates across channels. Handle DST skipped or duplicated wall-clock times explicitly. For ambiguous provider timeouts without idempotency, preserve unknown state rather than blindly sending a duplicate.

## Performance and cost

Pre-render public assets and request readings on demand. No midnight fan-out over all accounts and no live LLM calls in the reading path. Query by indexed account, day and due time; bound result sets and payloads. Benchmark cold/warm teaser latency, database rows read and written, p95 client timing, image export memory, retries and daily provider calls. Record traffic assumptions and date-stamped provider rates before giving cost projections. Exact spend is unknown at handoff.

## Delivery and privacy

Separate local, staging and production bindings, DBs, origins, application IDs and ad placements. Maintain migration history, dry-run migrations on representative databases, rehearse backup/restore, prefer expand-then-contract for mixed client versions. Keep a rollback procedure covering client, API and content pack independently. Kill switches for provider, channel and pack must preserve prior rights.

Collect only metrics needed to evaluate opt-in, full reads, rewarded unlock reliability, shares and retention. Separate share-sheet invocation from confirmed delivery; many platforms cannot report the latter. Do not log names, DOBs, raw Telegram initData, tokens, raw notification endpoints or ad identifiers. Define retention, account deletion and consent handling before public launch. Contacts may represent children: avoid uploading address books and suppress identifying details in sharing and notifications. Resolve audience classification, minors handling, ad consent and store disclosures with the operator before live inventory.

Release evidence should cover app signing, device logs, native notification assets, real permission flows, test placements and provider replay, localized store listings, linked-device restoration, low-memory export and open-source attribution. Working brand Zodmi has a known similar historical name ZodMe; final merchant/store and brand clearance remains an operator decision.
