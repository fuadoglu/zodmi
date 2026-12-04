# Reading selection, language and editorial production

## Generation sequence

1. Resolve the account's local day on the server and look up its plan. Personal uses account/day; paired uses account/contact/day. Reading kind selects the paired perspective and its separate entitlement.
2. Derive conventional Western date-based sign and element, Chinese lunar year animal and stem element from valid civil dates. Use one versioned table for every channel, including pre-New-Year January/February births. Verify boundary dates against an authoritative calendar before publishing a table. The demo documents its fixed Western cusp convention.
3. Filter by mode, relationship applicability and availability of reviewed language variants. Explicit custom relationships use neutral copy unless the user chose a known class. Gender is optional and never a proxy for interests.
4. Score recent scenes down. Prioritize semantic novelty, not just changed words. Suggested starting cooldowns are 30 readings for a scene, 7 for a motif, 5 for an opening. Degrade gracefully when the catalog is small. Signs and elements have a modest editorial influence; both participants contribute. Use a stable seeded tie-breaker.
5. Pin pack, scene, relationship variant, opening and body identifiers before returning the teaser. Selecting either paired kind first produces the same paired plan. On language changes render the same meaning in the requested locale. Edits to the catalog affect new plans only.
6. Use short, warm, concrete observations, no unsolicited instructions or fictitious certainty. The notification, teaser, text body and share image must agree. No numerical relationship probabilities. Names should be optional vocatives that respect the language's rules.
7. Author and optionally generate drafts offline in batches. Human editorial review gates publication. Reject missing paired perspectives, excessive lexical or semantic similarity, unsatisfied teasers, broken glyphs, names or identifiers in export payloads. Use meaningful relationship variants; changing an icon alone is insufficient.

## Locale and scale

Target at least 30 fully supported release locales. AZ/TR/EN are the first vertical slice, not a 30-language release. The proposed roster is recorded in config/locales.json and may be adjusted by the owner before commissioning. Use canonical BCP 47 codes, native-language labels, Intl for dates and local time, RTL-aware layout and bundled glyph coverage. Do not count translated navigation with untranslated readings as a supported language. If a pinned reading lacks a requested translation, disclose and offer an available language without changing plan or charging again.

Each pack has a coverage manifest and review state per locale and reading kind. Editorial review should include a native reader and a 30-day per-person simulation. Initial planning target: 90 distinct personal scenes and 90 paired themes, with both paired perspectives and varied realizations. Treat this as a sizing assumption subject to measured repetition and editorial capacity. Benchmark daily results across varied accounts and pair types rather than promising global uniqueness.

## Deterministic fixtures

Use fixed time and timezone in tests. Example: 1986-10-22 maps to Libra/air and Fire Tiger. 1986-02-08 is in the Ox year; 1986-02-09 starts the Tiger year. 2024-02-09 is Rabbit; 2024-02-10 starts Dragon. Invalid dates and dates in the future must fail input validation. Check leap day. Keep calendar snapshots and algorithms versioned.

## Concrete selection and uniqueness policy

Within each relation-appropriate pool select a semantic theme before choosing its complete authored realization. Keep teaser/body as an authored unit; do not splice unrelated openings and endings. Store a scene hash and motif/opening metadata per reading. Lock algorithmVersion and profile/context snapshots in the first plan for that day. Both paired bodies are pinned in that plan even if only one is requested.

Starting ranking parameters are explicit tuning defaults: novelty 0.60, date-derived thematic affinity 0.15 and stable account/day seed 0.25. Normalize novelty and affinity to [0,1]. Hard exclusions for wrong relation or missing reviewed text happen before ranking. Drop scene cooldown only after motif and opening preferences are relaxed in a documented order; emit an aggregate repeat reason without personal text. Names never determine personality or ranking. Do not learn topic preferences from ad failure or add an explicit like control.

Use a stable server-derived tie-breaker to prevent reroll by client refresh. Concurrent callers insert under a unique day key and use the winning plan. Two separate accounts for the same real-life pair are independent observations; global symmetry is not promised. The same account/contact across linked channels must be consistent.

Global uniqueness is not attainable by assigning everyone a small finite library. The release target is no semantic-scene repeat within 30 requested days for a subject with a complete catalog, multiple realizations across different accounts and relation-specific wording. Report measured collision and repetition rates in batch simulations. This target does not mean a statistically calibrated future-event prediction.

## Languages and pack publication

Use config/locales.json as the proposed 32-locale release roster, with AZ/TR/EN first. Keep scripts, pluralization, name forms and font resources explicit. Each paired theme should contain two perspectives for every eligible relation class, not just one universal paragraph. For publication validate schema, language coverage, review status, two linked perspectives, text length/export fit, novelty metadata and forbidden identifiers. Import drafts into staging first, publish immutable version IDs and atomically switch the active pack pointer. Reverting that pointer affects new days; pinned old readings keep their pack.

Operator editorial review is a real dependency. Codex can generate and validate drafts, coverage reports and layouts but cannot fabricate a native-language review record. Optional offline model usage belongs in the content toolchain, with prompts/version and input provenance stored for reproducibility. Public runtime clients fetch only the entitled localized body.
