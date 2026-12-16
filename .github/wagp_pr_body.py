#!/usr/bin/env python3
"""Write the WAGP pull request description from tools/tracker_data.json."""
import json
from collections import Counter
from pathlib import Path

d = json.loads(Path("tools/tracker_data.json").read_text(encoding="utf-8"))
t, P = d["tracker"], d["projects"]
c = Counter(x[2] for p in P for x in p["tasks"])
rows = "\n".join(
    f"| {p['name']} | {p['priority']} | {len(p['tasks'])} | {'yes' if p['caution'] else 'no'} | {p['status']} |" for p in P)
print(f"""<!-- claude-projects-attribution: {{"github_login":"djedyed"}} -->
_Requested by **Ed** · [project thread](https://claude.ai/code/project/chan_01YUeBAj4jhds8QAFF2kNvAZ?thread=cmsg_01YUeBAj4jhds8QAFF2kNvAZEvxQ6hi7bzH9guYZaaC3Ai)_

## {t['title']} v{t['version']}

Synced {t['synced']}. {t.get('source_note', '')}

**{len(P)} groups, {sum(c.values())} tasks:** {c['done']} done, {c['progress']} in progress, {c['notstarted']} not started.

| Group | Priority | Tasks | Caution | Now |
|---|---|---|---|---|
{rows}

`tools/selfcheck.py` passed in the WAGP check workflow before this pull request was opened. Merging publishes the dashboard on GitHub Pages.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_012FRAbT2wbGc5nz9n6W6aXm
""")
