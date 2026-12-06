#!/usr/bin/env python3
"""Build companies.json: difficulty + companies that asked each LeetCode problem in the plan.

Source: the community-maintained company-wise lists at
https://github.com/liquidslr/leetcode-company-wise-problems (snapshot as of June 2025).
Company tags are crowd-sourced, so treat them as a rough signal, not ground truth.

    git clone --depth 1 https://github.com/liquidslr/leetcode-company-wise-problems /tmp/cw
    python3 scripts/companies.py /tmp/cw
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
plan = json.loads((ROOT / "plan.json").read_text(encoding="utf-8"))
src = Path(sys.argv[1])

# Difficulty for problems that no company list mentions (LeetCode's official rating).
FALLBACK = {1971: "Easy"}


def slug_of(url):
    m = re.search(r"leetcode\.com/problems/([^/]+)", url or "")
    return m and m.group(1)


wanted = {}  # slug -> LeetCode number
for p in plan["problems"]:
    if p["source"] == "LeetCode":
        wanted[slug_of(p["links"][0]["url"])] = p["num"]
    if p.get("lc_equiv"):
        wanted[slug_of(p["lc_equiv"]["url"])] = p["lc_equiv"]["num"]
    for e in p.get("extensions", []):
        if e["type"] == "problem" and e.get("source", "LeetCode") == "LeetCode":
            wanted[slug_of(e["url"])] = e["num"]
        if e.get("lc_equiv"):
            wanted[slug_of(e["lc_equiv"]["url"])] = e["lc_equiv"]["num"]

hits, difficulty, size = defaultdict(list), {}, {}
for f in sorted(src.glob("*/5. All.csv")):
    company = f.parent.name
    rows = list(csv.DictReader(f.open(encoding="utf-8")))
    size[company] = len(rows)
    for r in rows:
        num = wanted.get(r["Link"].rstrip("/").split("/")[-1])
        if num is not None:
            hits[num].append((float(r["Frequency"] or 0), company))
            difficulty[num] = r["Difficulty"].title()

out = {}
for num in sorted(set(wanted.values())):
    # companies with the biggest question banks (a rough proxy for how well known they are) first
    ranked = sorted(hits[num], key=lambda x: (-size[x[1]], -x[0], x[1]))
    out[str(num)] = {"difficulty": difficulty.get(num) or FALLBACK.get(num), "companies": [c for _, c in ranked]}
missing = [n for n, v in out.items() if not v["difficulty"]]
if missing:
    sys.exit(f"no difficulty for: {missing} (add them to FALLBACK)")
(ROOT / "companies.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(out)} problems, {sum(bool(v['companies']) for v in out.values())} with company tags")
