# Acceptance matrix

IDs are stable; link tests or device evidence to them. The examples in fixtures/readings.json are synthetic. The preparing agent verified fixture consistency only.

| ID | Scenario | Expected result |
| --- | --- | --- |
| R01 | Two same-day requests race, or two linked clients request the same kind | One plan and one reading, identical teaser |
| R02 | Locked response, language switch or page reload before reward | No body, spoiler, full private pack or share payload in response or production client |
| R03 | Successful verified reward, retry and replay | Same entitlement; one grant; scope limited to original account, person, day and kind |
| R04 | Closed ad, no fill, invalid signature, callback delayed or offline return | Honest pending/locked state; valid late completion restores original day's right |
| R05 | Read same card on linked clients in another supported language | One plan and right; same meaning, no second ad |
| R06 | Open pair compatibility first; open daily pair second; then try another person | Same first pair theme, separate texts and rights, distinct other pair |
| R07 | Rename a contact, add two contacts with same nickname, delete one | Stable IDs, existing rights preserved on rename; other contact unaffected |
| R08 | Try another account's object ID, link code replay, expired Telegram login | No information disclosure or unauthorized link |
| R09 | Different timezones, DST, leap dates, local midnight and birthday | Correct local days, validated symbols and at most one scheduled reminder |
| R10 | Three kinds × all supported locales, with long text and RTL | 1080 × 1920 PNG, correct glyphs, no names/DOB/relation labels, share or save fallback |
| R11 | Four organic days versus repeated sessions or notification taps | Learn only from eligible organic days; user preference respected |
| R12 | 30-day content replay per profile and relation class | Novelty measured across generated meanings and text; failed validation or writer timeout cannot start an ad; repeated prepare coalesces; measured repeat reasons, consistent teaser/body, no advice or fabricated odds |
| R13 | Release build with development ad/auth adapter or missing provider | Simulated grant unavailable; production never silently grants access |
| R14 | Purge account, revoke push, restore backup and roll back a content release | Private data lifecycle verified; unaffected accounts and prior entitled versions remain usable |
| R15 | Offline reopen, screen reader, keyboard, reduced motion, large fonts, device export | Recover gracefully; labels usable; real device evidence before launch |
| R16 | Scale from three pilot locales to release roster | At least 30 complete reviewed locales; explicit fallback and stable plan when translation unavailable |

| R17 | M0 native bridge spike using exact pinned SDK/plugin majors | Build logs, custom_data support and actual device/share status recorded before the adapter is relied on |
| R18 | Edit DOB or relationship after a teaser and reopen either paired kind | Original day plan remains pinned; next unpinned day uses revised context |
| R19 | Switch from a guest with content to another account or replay a pairing completion | Explicit identity switch, isolated cache, one-time exchange and no silent data merge |
| R20 | Render pending/no-fill/error states, cancel share, restart offline | No duplicate charge or optimistic grant; reusable navigation; supported PNG fallback |
| R21 | Publish and roll back a new generator configuration while old readings exist | New pointer affects new plans; old entitled text remains available from the immutable render |
| R22 | One due reminder before any app request, then app opens | Sender and client consume the same persisted daily scene and obey the one-dispatch key |
