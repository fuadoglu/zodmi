# Working in Zodmi

Read README.md, docs/PRODUCT.md, docs/DECISIONS.md, docs/DELIVERY.md and docs/STATUS.md. Follow docs/AGENT-METHOD.md for the work cycle and completion evidence. The user's current instructions take precedence. Use feature branches and reviewable changes.

## Fixed product decisions

Only voluntary rewarded ads monetize readings. A rewarded unlock is scoped to one account, person, kind and local day. Preserve rights when the user changes language or renames a saved person. Both pair kinds share a semantic daily plan and have distinct bodies and entitlements. Use relationship-aware copy. No advice block, like flow or text-copy sharing. Export PNG at 1080 × 1920 with zodiac symbols and without names, DOB or relationship labels. Use the share label for pairs.

## Engineering defaults

Use the stack and narrow platform adapters in DECISIONS.md. Keep domain rules pure and inject clock/seed. Validate requests at runtime; use owner-scoped prepared SQL, database constraints and atomic D1 batches. Pin a plan before returning a teaser. Locked responses and public bundles must exclude private bodies. Clear private client caches on account change. Keep development reward and login adapters out of release configurations.

## Work method

Resolve the earliest incomplete dependency, implement through real user entry points, exercise success/failure/retry/concurrency and inspect actual visuals. Run the relevant acceptance IDs, retain evidence and update STATUS.md. A full-project task proceeds through available stages; a missing vendor credential is an explicit dependency for that integration. Prefer existing logic, small components and direct code. Use official docs for SDK choices and record compatibility evidence before relying on them.

## Handoff and authority

Keep secrets out of commits and logs. Public examples are synthetic. New artifacts must have known licensing. The public design reference is written guidance; the earlier embedded prototype assets were not published. Record migrations, rollback and unverified behavior in the PR. Do not treat mocks, draft translations or untested native integrations as production proof. Public deployment, paid resources and destructive operations follow the user's existing authority and permissions.
