# MWAP Project Tracker

Dashboard for four of Ed's WhatsApp groups, tracked as projects with the WAGP pattern: 🇿🇼ZiZa Logistics 🇿🇲 (grain haulage), 📈IT💻📉, Masvingo Economic Front and TGDD (gold due diligence). Built in the same format as [serenitydtk](https://edmundondo.github.io/serenitydtk/).

| File | What it is |
|---|---|
| `index.html` | The dashboard: search, filters, PDF/CSV/EPUB export, confidence on every task, Listen bar (Alt+L) |
| `MWAP_Project_Tracker.xlsx` | The same data as a spreadsheet, with a formula-only Dashboard tab and an HQ Check tab |
| `MWAP_Project_Tracker_Summary.md` | Narrative briefing per group, with caution notes and an audit note |
| `MWAP_Briefing_01_…mp3`, `MWAP_Briefing_02_…mp3` | The summary, read aloud in two parts (free Kokoro voice) |
| `tools/tracker_data.json` | The one source of truth for all of the above |

## Updating

1. Edit `tools/tracker_data.json` (new tasks, statuses, groups, version, sync date).
2. `python3 tools/sync_html.py` writes the data, title and version into `index.html`.
3. `python3 tools/gen_xlsx.py` rebuilds the spreadsheet.
4. Update the summary, then `python3 tools/selfcheck.py`. It must pass every check before a commit: JS syntax, version in every spot, the three files agreeing task by task, Excel formulas recalculating correctly, confidence ranges, caution notes, a privacy scan and the read-aloud pieces.

## Privacy

This repo is public. Phone numbers, bank details, private emails, voice notes and ID documents stay in WhatsApp and are never committed; the self-check scans for them.

---

<p align="center"><img src="assets/matokipedo-logo.png" alt="Matokipedo" width="40" height="40"><br>Live infrastructure monitoring by <b>Matokipedo</b></p>
