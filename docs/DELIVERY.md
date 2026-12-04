# Implementation plan

All implementation stages are pending. See [STATUS.md](STATUS.md), [agent method](AGENT-METHOD.md), [decisions](DECISIONS.md) and the [acceptance matrix](ACCEPTANCE.md). The complete product scope covers native iOS/Android, web and Telegram, with at least 30 reviewed locales. A local pilot is an intermediate checkpoint.

| Stage | Deliverable | Completion evidence |
| --- | --- | --- |
| M0 · Feasibility first | Pin compatible toolchain; native shell; first PNG, ad-bridge and push experiments; provider and device capability matrix | Versions and commands, actual build results, SDK custom_data and verification support, file-share results where devices exist; each unresolved external dependency identified |
| M1 · Local vertical slice | Workspace, local Worker/D1 migration, guest session, AZ/TR/EN profile, teaser, personal reading, explicit development reward, reload restoration | Clean install and start commands; Playwright through forms; ownership tests; schema and response boundaries; development grant absent in production |
| M2 · Content and people | Immutable contacts, person-first UI, paired daily plan, compositional planner, typed frames, locale grammar compiler, coverage checks, deterministic realization and pinned calendar | Either paired kind opened first; independent rights; rename/delete; golden calendar cases; concurrency, locale switch and 30-day simulations |
| M3 · Platform delivery | Web, Capacitor shells, Telegram webhook/Mini App, explicit device linking and PNG share adapters | Session restoration, account-switch cache isolation, preview/files on actual native devices, Telegram entry validation and staging parity report |
| M4 · Reward integration | Verified native callbacks and approved channel-specific reward adapter(s); pending/late/offline recovery; kill switches | Replay and bad-signature tests, provider test-inventory evidence, no duplicated rewards and documented country/environment availability |
| M5 · Reminders | Fixed/adaptive preferences, due-time scheduler, quiet hours, birthday replacement and one-channel dispatch | Injected clock/DST tests; actual delivery logs; opt-out and expired-token cleanup; behavior remains honest where delivery/tap evidence is unavailable |
| M6 · Release verification | At least 30 activated and reviewed locales, performance/cost benchmark, privacy/deletion, backup/rollback and store artifacts | CI and device evidence, complete coverage manifest, signed builds, operator-configured infrastructure, release checklist |

## Execution sequence

Start with M0 experiments early enough to change a fragile platform choice before extensive native UI work. Missing external resources block the associated verification, not independent M1 development. Complete the end-to-end M1 checkpoint before distributing work over numerous screens. M2 builds on the working data path. M3 and M4 use M0's validated adapters. M5 uses finalized sessions and content plans. M6 proves the advertised cross-platform and language scope.

Under a full-project assignment continue stage by stage within available tools and authority. Each stage has reviewable commits/PRs, reproducible local setup and recorded evidence. Do not stop at M1 merely because it was the first task. Under a milestone-specific assignment, finish that milestone and report the exact next dependency.

## First functional checkpoint

M1 includes typed runtime contracts, one committed lockfile, migrations and reset instructions, a small production-path pilot rule set and locale grammars and a real browser smoke test. Store the selection before returning the teaser. The same account sees the same unlocked reading after reload. Validate a second account cannot fetch it. A directory scaffold or isolated algorithm test does not demonstrate this path.

## Operator dependencies by stage

M0 needs available platform build tooling and test/provider access for external experiments. M3 native builds need Apple/Android signing and device paths when distribution is requested. M4 needs publisher placements and consent configuration for the selected inventory. M5 needs push destinations and provider credentials. M6 needs the language review record and live operational resources. Record exactly what is missing and carry on with independent work.
