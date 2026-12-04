# Reminders, cost and release operations

## Reminder algorithm

Default to off. After the first reading, offer local time and fixed/adaptive mode. Store the delivery channel, user-selected quiet hours, timezone and opt-in. Initial baseline uses the preferred local time. An established user may choose fixed mode or turn reminders off at any point.

Start adaptive estimation after four distinct past days of organic opens. Use a rolling 42-day window, 14-day half-life, 15-minute candidate slots and separate weekday/weekend weights. Normalize sessions so a burst counts at most as one day. Suggested target is 10 minutes before likely use with about a 50-minute smoothing window. These are tunable defaults. Preserve local quiet time, bound day-to-day drift to 30 minutes and reschedule when zone changes. Treat notification taps as a separate source. Do not interpret ad failures as user preference.

For an already read personal card, suppress its generic reminder. Birthday greeting takes the day's one delivery; it remains free in-app. Define and test a Feb 29 birthday policy before scheduling it in non-leap years. Aggregate ignored reminders only where observation is reliable; reduce cadence after repeated ignores. Avoid partner details in lock-screen messages. Due-index lookup, leases, per-day unique dispatch keys and provider IDs control duplicates across channels. Handle DST skipped or duplicated wall-clock times explicitly. For ambiguous provider timeouts without idempotency, preserve unknown state rather than blindly sending a duplicate.

## Performance and cost

Pre-render public assets and request readings on demand. No midnight fan-out over all accounts and meter AI writing on explicit preparation or requested localization; reuse accepted renders. Query by indexed account, day and due time; bound result sets and payloads. Benchmark cold/warm teaser latency, database rows read and written, p95 client timing, image export memory, retries and daily provider calls. Record traffic assumptions and date-stamped provider rates before giving cost projections. Exact spend is unknown at handoff.

## Delivery and privacy

Separate local, staging and production bindings, DBs, origins, application IDs and ad placements. Maintain migration history, dry-run migrations on representative databases, rehearse backup/restore, prefer expand-then-contract for mixed client versions. Keep a rollback procedure covering client, API and content pack independently. Kill switches for provider, channel and pack must preserve prior rights.

Collect only metrics needed to evaluate opt-in, full reads, rewarded unlock reliability, shares and retention. Separate share-sheet invocation from confirmed delivery; many platforms cannot report the latter. Do not log names, DOBs, raw Telegram initData, tokens, raw notification endpoints or ad identifiers. Define retention, account deletion and consent handling before public launch. Contacts may represent children: avoid uploading address books and suppress identifying details in sharing and notifications. Resolve audience classification, minors handling, ad consent and store disclosures with the operator before live inventory.

Release evidence should cover app signing, device logs, native notification assets, real permission flows, test placements and provider replay, localized store listings, linked-device restoration, low-memory export and open-source attribution. Working brand Zodmi has a known similar historical name ZodMe; final merchant/store and brand clearance remains an operator decision.

## Operational defaults to implement and measure

Use a short-lived per-account/day dispatch lease and recheck consent plus already-read state immediately before delivery. The idempotent daily key is established before the provider call. On a known failure release/reschedule with capped backoff inside quiet hours. On ambiguous outcome preserve unknown state for reconciliation. The sender consumes the same persisted scene as the app, including when no app request created it yet. Only eligible opted-in accounts whose reminder is due need that on-demand plan.

Choose Feb 28 as the default greeting day for Feb 29 births in non-leap years, using the account's local timezone; document it in preferences and test it. Preserve the one-contact-per-day rule. These are application conventions subject to owner revision.

Benchmark cost as requests and rows per active day, cost per 1,000 verified unlocks, generation tokens, rejected and abandoned renders, and locale review workload and push attempts per successfully delivered reminder. State rates, traffic and retry assumptions separately. A p95 warm private-read API duration of 500 ms and initial compressed application JS of 200 KiB are starting engineering budgets; exclude optional ad SDKs and per-script fonts from the JS budget and report them separately. Measure client-facing network latency as a distinct value. A failed budget is a profiling task, not permission to omit required behavior.

Track consented activation, reading opens, pending-to-unlocked time, export completion and cohort returns using pseudonymous identifiers. Define exports as local file creation or share-sheet invocation according to observable events. Attribute ad revenue only from provider reporting. Keep ads optional and make cadence reduction inspectable in settings. Use fixed/adaptive scheduling comparisons before claiming the algorithm improves return visits.

Define a deletion and retention matrix for sessions, contact data, private plans, rewards, dispatch records and aggregates during M1, and verify it before enabling external analytics. Keep business retention decisions separate from SDK defaults. Any provider-required record must be documented with its purpose and retention, without retaining full DOB or narrative merely for analytics.
