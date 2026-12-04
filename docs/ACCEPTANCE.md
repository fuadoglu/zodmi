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
| R12 | 30-day content replay per profile and relation class | Measured novelty and repeat reasons, consistent teaser/body, no advice or fabricated odds |
| R13 | Release build with development ad/auth adapter or missing provider | Simulated grant unavailable; production never silently grants access |
| R14 | Purge account, revoke push, restore backup and roll back a content release | Private data lifecycle verified; unaffected accounts and prior entitled versions remain usable |
| R15 | Offline reopen, screen reader, keyboard, reduced motion, large fonts, device export | Recover gracefully; labels usable; real device evidence before launch |
| R16 | Scale from three pilot locales to release roster | At least 30 complete reviewed locales; explicit fallback and stable plan when translation unavailable |
