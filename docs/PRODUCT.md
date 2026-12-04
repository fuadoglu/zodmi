# Product and experience

## Daily loop

The home screen presents one short, personal sentence before the user chooses to watch a rewarded ad. The body delivers on that sentence with a natural, friendly observation. No advice section, like button or extra ad-explanation paragraphs. Reopening, changing language, reading a birthday greeting and sharing an unlocked card are free. Rewarded ads are the sole monetization channel.

| Reading | Semantic plan | Separate daily unlock | Share CTA |
| --- | --- | --- | --- |
| Personal | One account and local day | Personal reading | Story paylaş |
| Between you today | Pair and local day, shared with compatibility | This person and this kind | Paylaş |
| Compatibility today | Same pair plan, different perspective | This person and this kind | Paylaş |

The two pair readings are daily possibilities. Avoid numerical success odds and claims about another person's hidden thoughts. A personal reading never unlocks a pair reading. A change to a saved contact's nickname must preserve ID and rights.

## Screens

- Onboarding proposes a language using supported device preferences first, region as fallback, then English. Always show a manual selector in the language's own name. Ask for name or nickname, birth date and optional gender. Birth symbols update immediately.
- Home leads with a short line on a light reading surface, eclipse artwork and a compact zodiac mark. One primary unlock action. The Together section starts with saved people, then an add action.
- Save multiple people, including multiple friends or children. Each has an opaque ID, nickname, date of birth and optional relationship. Support partner, spouse, friend, parent, child, sibling, relative, colleague and custom/other. A relationship icon connects names. Suppress explicit relationship labels on readings and share cards. Edit in the person view.
- Select a person, then Between you today or Compatibility today. The first describes a possible moment; the second describes how the two perspectives might meet. Both lead to a PNG preview, then OS file sharing or save-image fallback. No text-copy flow.
- Produce 1080 × 1920 portrait PNGs locally in all clients able to draw them. Use heading, date, teaser, body and Zodmi signature; one zodiac glyph for personal, two for pair. Exclude names, DOB, relationship labels and identifiers from visible art, filenames and metadata. Telegram chat can open the Mini App to export. No extra ad.
- Notifications live in settings. A birthday greeting appears on the day and may replace the daily reminder. Use the same open-source icon family and visual vocabulary. Device chrome follows OS capabilities.

## Visual acceptance

Use the reference for tone, spacing, person-first navigation, eclipse artwork and light reading panels. Respect safe areas, keyboard focus, dynamic text, contrast, RTL and reduced motion. Cover a 320px viewport, long names, missing stored glyphs and longer translations. At release, verify the primary flow and image export on an iPhone and an Android device.

## Error and recovery states

| Trigger | UI state | Follow-through |
| --- | --- | --- |
| Network failure before teaser | Inline retry with prior navigation available | Do not consume a right or invent a new daily outcome |
| No inventory or unsupported environment | Brief localized unavailability and return/retry | Keep previously opened cards usable; no paid alternative |
| Ad closes while server verification is pending | One pending view and bounded check | Restore after reload; avoid offering another ad for the same attempt |
| Share sheet cancelled | Return to the same unlocked reading | No success claim and no new ad |
| Device has no file-sharing API | PNG preview and save image | No text-copy substitute |
| Locale unavailable for pinned plan | Offer an available language | Keep the same plan and entitlement |
| Contact renamed or relation corrected after today's teaser | Show current identity UI with pinned text | New content context applies on the next unpinned day |

## Meaning and differentiation

A parent's card must be appropriate for a parent. Adult romantic framing cannot flow to parent, child or colleague. Keep a neutral context for a missing/custom relation. Do not infer adulthood or relationship from a name or a gender field. Compatibility today interprets the interaction described by Between you today from both sides. It must add a distinct perspective worth its own optional ad. The main screen never forces people setup before reading the personal card.

These are scope decisions. Final visual polish still requires screenshots, exported PNG inspection and device review. Use the design tokens in the written reference as a starting point; examine spacing and hierarchy at actual mobile sizes before declaring a UI milestone complete.
