#!/usr/bin/env python3
"""Create a note template for every problem in plan.json (existing files are never overwritten)."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
plan = json.loads((ROOT / "plan.json").read_text(encoding="utf-8"))
phase_idx = {p["key"]: i + 1 for i, p in enumerate(plan["phases"])}
lang = plan.get("language", "Java").lower()

TEMPLATE = """---
status: todo        # todo / done / redo (solved, but needs another pass)
date:               # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating:             # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day {day} · {title}

{links}

## Approach

<!-- In your own words: what is the key insight, and why does it work? -->

## Code

```{lang}

```

- Time complexity:
- Space complexity:

## Pitfalls / Takeaways

-

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
"""

def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    while len(s) > 48 and "-" in s:  # trim whole words, not mid-word
        s = s.rsplit("-", 1)[0]
    return s

created = 0
for p in plan["problems"]:
    d = ROOT / "notes" / f"{phase_idx[p['phase']]:02d}-{slugify(next(x['name'] for x in plan['phases'] if x['key'] == p['phase']))}"
    d.mkdir(parents=True, exist_ok=True)
    if any(d.glob(p["id"] + "*.md")):
        continue
    links = "\n".join(f"- [{l['label']}]({l['url']})" for l in p["links"])
    (d / f"{p['id']}-{slugify(p['title'])}.md").write_text(
        TEMPLATE.format(day=p["day"], title=f"{p['source']} {p['num']} · {p['title']}", links=links, lang=lang),
        encoding="utf-8")
    created += 1

# optional extension problems get the same kind of note, in the same folder as their parent
for p in plan["problems"]:
    for e in p.get("extensions", []):
        if e["type"] != "problem":
            continue
        d = ROOT / "notes" / f"{phase_idx[p['phase']]:02d}-{slugify(next(x['name'] for x in plan['phases'] if x['key'] == p['phase']))}"
        d.mkdir(parents=True, exist_ok=True)
        if any(d.glob(e["note_id"] + "*.md")):
            continue
        carl = next(l["url"] for l in p["links"] if "programmercarl.com" in l["url"])
        parent = f"- Optional extension of Day {p['day']} · {p['source']} {p['num']} · {p['title']}"
        if e.get("hard"):  # a hard problem moved out of the main plan keeps its own links
            links = parent + " (Hard: moved out of the main plan, do it whenever you like)\n" + \
                "\n".join(f"- [{l['label']}]({l['url']})" for l in e["links"])
        else:
            links = f"- [LeetCode {e['num']}]({e['url']})\n{parent} (recommended in [Carl's article]({carl}))"
        kind = "optional, hard" if e.get("hard") else "optional"
        (d / f"{e['note_id']}-{slugify(e['title'])}.md").write_text(
            TEMPLATE.format(day=p["day"], title=f"{e.get('source', 'LeetCode')} {e['num']} · {e['title']}", links=links, lang=lang)
                .replace(f"# Day {p['day']} · ", f"# Day {p['day']} ({kind}) · ", 1),
            encoding="utf-8")
        created += 1
print(f"created {created} note(s)")
