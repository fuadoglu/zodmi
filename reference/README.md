# Screen reference for implementation

This is the public design handoff. The earlier local prototype used the name Səma. Implement the production brand as Zodmi.

| Screen | Hierarchy | Primary interaction |
| --- | --- | --- |
| First entry | Proposed language, minimal name/date inputs, birth sign once date is valid, optional gender | Save profile |
| Daily home | Compact profile entry, greeting and local date; eclipse illustration over an ivory editorial reading surface; one teaser, one action | Unlock, or reopen today's reading |
| Together on home | Saved people with zodiac medallions and small relationship icons; add-person affordance | Select a person |
| Selected person | Two names and signs connected by the relationship icon, optional edit; two daily reading types | Choose the reading |
| Reading detail | Kind, concise identity context, teaser and gated body; share action on unlock | Share the portrait card |
| Ad pending or unavailable | Explain only the actual state, preserve teaser and navigation | Restore, retry or return |
| Notifications | Profile settings, opt-in, preferred time, adaptive toggle, daily/birthday preview | Update preferences |

Visual direction: plum night backgrounds, copper eclipse, warm ivory reading sheet, dark ink for text, restrained gold zodiac marks, consistent open-source Lucide line icons. Use a serif with Azerbaijani glyph coverage for readings and a legible sans-serif for controls. Use local, licensed assets; test glyph coverage in every supported script. Text must remain readable with long names, RTL and large type.

Share personal readings with one zodiac sign and paired readings with both signs in an orbit. Use the plain share label for paired readings. No copy-text fallback. Share sheet with file support or downloadable 1080 × 1920 PNG. Keep both names, dates of birth and relationship labels private. Test actual file dimensions and native handoff, not just the preview mockup.

Recreate the design from these rules using properly licensed inputs. Publication of old prototype source or embedded artwork is outside this public handoff.

## Starting design tokens and review states

Use night #18151E, raised plum #24202A, ivory #F1E8DB, dark reading ink #332D35 and restrained gold #EAC99A as initial tokens. Confirm actual contrast for each role. Prefer 44px or larger touch areas, mobile body text around 17–20px with 1.6 line height, serif reading titles and compact sans-serif controls. The eclipse is decorative; keep its accessibility tree silent. Zodiac marks include meaningful localized labels where they convey a sign.

Capture home, person selection, locked/opened reading, ad pending/unavailable, share preview and profile at 320/390/430px and a desktop width. Include expanded text, RTL, long names and large system fonts. Record screenshots from the actual runtime, inspect them, and record any remaining issue. A hand-drawn composition or DOM mock is supplemental evidence. The current art direction has been discussed with the owner, but a final device UI review remains pending.
