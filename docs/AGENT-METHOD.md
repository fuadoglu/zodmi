# Codex execution method

## Working agreement

The owner defines the product and can revise any requirement. The implementing agent owns routine reversible engineering decisions, debugging and completing its agreed slice. Use the current user instruction first, then AGENTS.md, PRODUCT.md, DECISIONS.md and the contracts. Consult CONTENT.md and OPERATIONS.md for their domains. Record genuine conflicts rather than silently rewriting the product. The earlier UI remains a visual direction requiring inspection, never a verified production baseline.

## Cycle for each slice

1. Inspect repository status, the latest committed specification and docs/STATUS.md. Read only relevant instructions. Respect unrelated working changes.
2. Select the next incomplete dependency. Write a short task note in the PR with its contract, affected screens, acceptance IDs and the expected observable outcome.
3. Resolve the smallest uncertainty first. Validate an SDK/API against official documentation and a spike when behavior is external. Record exact versions and actual constraints.
4. Implement through the normal user entry point and storage path. Build validation, migration, ownership and error recovery together. Keep pure domain rules testable with an injected clock and seed.
5. Check the affected acceptance cases. Use normal browser forms and controls for E2E. Open the screenshots and exported images, inspect actual device behavior when available, and correct failures before calling the slice done.
6. Review the diff as a maintainer. Trace one success, failure, retry, ownership violation and concurrent request. Examine locale expansion and private response/asset leakage.
7. Commit a reviewable change with reproducible commands. Update milestone evidence, outstanding dependencies and the next executable task. Continue in-scope independent work through later slices if the current assignment authorizes the full project.

## Agent constraints

- Do not create a placeholder API that reports success for an integration it did not perform.
- Keep development grants, test identities and test push delivery explicit and uncallable in production configuration.
- Do not add unrequested monetization, like buttons, advice sections, copy-text sharing or relationship labels on exported art.
- Do not replace a verified server callback with a client flag or local entitlement.
- Do not mark draft translations, native mocks or generated signing placeholders as production completion.
- Use account-scoped SQL predicates and unique keys as the concurrency boundary. A pre-insert SELECT alone is insufficient.
- Prefer repository logic and small explicit interfaces. A new service, global store or abstraction needs a current caller.
- Unit tests target behavior and edge cases. Avoid tests that simply repeat implementation expressions. Keep integration tests for boundaries with meaningful failure risk.
- Never commit secrets, raw production user records or personal device data. Public documentation uses synthetic examples.
- Operator secrets, paid resources, public releases and destructive migration actions need the authority appropriate to that action. Ordinary local development proceeds without another permission loop.

## Completion evidence

A PR states what the user can now do, how to run it from a clean checkout, the exact checks and results, affected acceptance IDs, schema or content changes, and known unverified platform behavior. An unavailable tool is a specific pending dependency; choose another permitted verification route where one exists.

A milestone can be implementation-complete with external evidence pending only when that distinction is explicit in STATUS.md. It becomes release-verified once every relevant gate has evidence. A simulator, a local canvas export and a browser screenshot are distinct artifacts.

For a full-project assignment, work milestone by milestone and preserve reviewable commits/PRs. Pause only for a concrete blocked dependency or an operator decision that changes scope. Leave the tree consistent and a precise resumption task.
