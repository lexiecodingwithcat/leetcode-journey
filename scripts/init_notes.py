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
print(f"created {created} note(s)")
