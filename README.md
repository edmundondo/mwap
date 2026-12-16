# MWAP: WhatsApp groups as projects

This repo tracks Ed's WhatsApp groups as projects, using the WAGP (WhatsApp Group → Project) pattern. Three files always agree with each other:

| File | What it is |
|---|---|
| `index.html` | The live dashboard. One file, no build step. Opens in any browser or on GitHub Pages. Has a 🔊 Listen button. |
| `MWAP_Tracker.xlsx` | The same data as a spreadsheet: Groups, Tasks, Status Updates, Contacts, Reviewer Notes and a formula-only Dashboard. |
| `MWAP_Tracker_Summaries.md` | A short written briefing for each group. |

## Groups tracked (v1.0, synced 12/16/26)

| Group | Priority | Tasks | Caution |
|---|---|---|---|
| 🇿🇼ZiZa Logistics 🇿🇲 | high | 6 | no |
| 📈IT💻📉 | low | 3 | no |
| Masvingo Economic Front | medium | 6 | no |
| TGDD | high | 8 | yes |

## Updating

Export the WhatsApp chat again, rebuild all three files together, and bump the version in all six places in `index.html` (top comment, meta tag, header badge, footer tag, PDF stamp, EPUB title page).

Raw chat exports and media are deliberately not stored here, because this repo is public.
