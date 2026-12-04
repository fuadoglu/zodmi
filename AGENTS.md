# Working in Zodmi

Read README.md, docs/PRODUCT.md, docs/DELIVERY.md and the specifications linked for your slice. The user's current instructions take precedence. Treat the production contracts as authoritative where the old UX reference differs. Keep decisions about wording, unlock scope and private sharing intact.

## Implementation workflow

- Begin with the earliest incomplete dependency of the requested milestone. Deliver working vertical slices through normal entry points. Use a feature branch and keep each change reviewable.
- Keep shared rules pure TypeScript. Keep storage, native bridges, ad SDKs, Telegram validation and delivery services behind narrow adapters. Add packages only when a real caller requires them.
- Persist the selection before returning a teaser. Return full text only with the correct entitlement. Treat every incoming object ID as account scoped. Keep personal data out of logs, share exports and CDN caches.
- Exercise a slice locally without credentials using explicit development adapters. Release builds must fail closed for simulated auth, ad rewards or notification delivery. Never invent vendor callbacks. Do not ship reference assets containing locked production text.
- Keep UI copy in locale resources. Preserve Lucide attribution and font licenses. The public reference is a written design brief. Implement authorization server-side.
- Run the relevant acceptance cases, report actual commands, failures and unverified platform behavior in the PR. Update the delivery checklist only after evidence exists. Do not mark a simulated ad, push or share as a real-device integration.
- Keep credentials in environment-specific secret stores; commit placeholders only. Store signing, public release, live ad placements and external delivery require operator configuration. Lack of those credentials need not block local work.
