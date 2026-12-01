#!/usr/bin/env python3
"""Combine plan.json + notes/ + knowledge/ into the dashboard site in _site/.

Local preview:
    python3 scripts/build.py && python3 -m http.server -d _site 8000
"""
import datetime as dt, json, os, re, shutil, subprocess
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
plan = json.loads((ROOT / "plan.json").read_text(encoding="utf-8"))


def front_matter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    meta = {}
    if not m:
        return meta
    for line in m.group(1).splitlines():
        line = re.sub(r"\s+#.*$", "", line).strip()
        if ":" not in line:
            continue
        k, v = (s.strip() for s in line.split(":", 1))
        if v.startswith("[") and v.endswith("]"):
            v = [t.strip().strip("'\"") for t in v[1:-1].split(",") if t.strip()]
        meta[k] = v
    return meta


def git_done_date(path):
    """Date of the first commit that set status to done/redo."""
    try:
        out = subprocess.run(
            ["git", "log", "--format=%cs", "-G", r"^status:\s*(done|redo)", "--", str(path)],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        return out[-1] if out else None
    except Exception:
        return None


def schedule(start, n, rest):
    # rest uses the JS convention: 0=Sunday … 6=Saturday; Python weekday(): 0=Monday
    d, out = start, []
    while len(out) < n:
        if (d.weekday() + 1) % 7 not in rest:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


notes = {}
for f in sorted((ROOT / "notes").rglob("*.md")):
    m = re.match(r"(\d{3}-(?:x-)?(?:lc|km)\d{4})", f.name)
    if m:
        notes[m.group(1)] = f

sched = schedule(dt.date.fromisoformat(plan["start_date"]), len(plan["problems"]), set(plan.get("rest_weekdays", [0])))
today = dt.date.today().isoformat()


def note_fields(note_id):
    """Progress fields recorded in a note's front matter."""
    f = notes.get(note_id)
    meta = front_matter(f.read_text(encoding="utf-8")) if f else {}
    status = meta.get("status") or "todo"
    if status not in ("todo", "done", "redo"):
        status = "todo"
    date = meta.get("date") or None
    if status != "todo" and not date and f:
        date = git_done_date(f) or today
    lst = lambda k: meta.get(k) if isinstance(meta.get(k), list) else []
    return {"status": status, "date": date,
            "minutes": meta.get("minutes") or None, "rating": meta.get("rating") or None,
            "tags": lst("tags"), "reviews": sorted(lst("reviews")), "extras": lst("extras"),
            "note": f.relative_to(ROOT).as_posix() if f else None}


problems, optional = [], []
for p, sd in zip(plan["problems"], sched):
    problems.append({**p, "scheduled": sd, **note_fields(p["id"])})
    # optional extension problems: full notes of their own, shown under their parent
    for e in p.get("extensions", []):
        if e["type"] == "problem":
            optional.append({"id": e["note_id"], "ext_id": e["id"], "optional": True,
                             "parent_day": p["day"], "parent_note": problems[-1]["note"],
                             "day": p["day"], "phase": p["phase"], "scheduled": sd,
                             "source": "LeetCode", "num": e["num"], "title": e["title"],
                             "links": [{"label": f"LeetCode {e['num']}", "url": e["url"]}]
                                      + [l for l in p["links"] if "programmercarl.com" in l["url"]],
                             **note_fields(e["note_id"])})

knowledge = []
for f in sorted((ROOT / "knowledge").rglob("*.md")):
    if f.name.lower() == "readme.md":
        continue
    text = f.read_text(encoding="utf-8")
    meta = front_matter(text)
    h = re.search(r"^#\s+(.+)$", text, re.M)
    knowledge.append({"title": h.group(1).strip() if h else f.stem, "path": f.relative_to(ROOT).as_posix(),
                      "tags": meta.get("tags") or []})

# ---------- stats ----------
done = [p for p in problems if p["status"] != "todo"]
dates = sorted({p["date"] for p in done + [o for o in optional if o["status"] != "todo"] if p["date"]})
streak, d = 0, dt.date.today()
dset = set(dates)
if d.isoformat() not in dset:
    d -= dt.timedelta(days=1)
while d.isoformat() in dset:
    streak += 1
    d -= dt.timedelta(days=1)
phases = []
for ph in plan["phases"]:
    items = [p for p in problems if p["phase"] == ph["key"]]
    opt = [o for o in optional if o["phase"] == ph["key"]]
    phases.append({**ph, "total": len(items), "done": sum(p["status"] != "todo" for p in items),
                   "opt_total": len(opt), "opt_done": sum(o["status"] != "todo" for o in opt)})
stats = {"total": len(problems), "done": len(done), "redo": sum(p["status"] == "redo" for p in problems),
         "optional_total": len(optional), "optional_done": sum(o["status"] != "todo" for o in optional),
         "streak": streak, "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}

# ---------- output ----------
if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(ROOT / "site", OUT)
for d in ("notes", "knowledge"):
    if (ROOT / d).exists():
        shutil.copytree(ROOT / d, OUT / d)
data = {"start_date": plan["start_date"], "rest_weekdays": plan.get("rest_weekdays", [0]),
        "review_intervals": plan.get("review_intervals", [1, 2, 4, 7, 15, 30]),
        "language": plan.get("language"), "phases": phases, "problems": problems,
        "optional": optional, "knowledge": knowledge, "stats": stats,
        "repo_url": f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{os.environ['GITHUB_REPOSITORY']}" if os.environ.get("GITHUB_REPOSITORY") else None}
(OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

pct = round(100 * stats["done"] / stats["total"])
(OUT / "badge.json").write_text(json.dumps({"schemaVersion": 1, "label": "LeetCode plan",
    "message": f"{stats['done']}/{stats['total']} · {pct}%", "color": "2da44e"}, ensure_ascii=False), encoding="utf-8")

# progress image embedded in the README
W, row, top = 640, 26, 74
H = top + row * len(phases) + 16
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">',
     "<style>.t{fill:#1f2328}.m{fill:#59636e}.tr{fill:#d1d9e0}.f{fill:#2da44e}.o{fill:#9be9a8}"
     "@media (prefers-color-scheme:dark){.t{fill:#f0f6fc}.m{fill:#9198a1}.tr{fill:#3d444d}.f{fill:#3fb950}.o{fill:#1f6f35}}</style>",
     f'<text class="t" x="0" y="22" font-size="18" font-weight="600">Progress {stats["done"]}/{stats["total"]} ({pct}%)</text>',
     f'<text class="m" x="{W}" y="22" font-size="13" text-anchor="end">{streak}-day streak · {stats["redo"]} to redo · optional {stats["optional_done"]}/{stats["optional_total"]}</text>',
     f'<rect class="tr" x="0" y="36" width="{W}" height="10" rx="5"/>',
     f'<rect class="f" x="0" y="36" width="{W * stats["done"] / stats["total"]:.1f}" height="10" rx="5"/>']
bx, bw = 150, W - 150 - 70
for i, ph in enumerate(phases):
    y = top + i * row
    all_ = ph["total"] + ph["opt_total"]
    w = bw * ph["done"] / all_
    wo = bw * ph["opt_done"] / all_
    s += [f'<text class="t" x="0" y="{y + 9}" font-size="13">{escape(ph["name"])}</text>',
          f'<rect class="tr" x="{bx}" y="{y}" width="{bw}" height="10" rx="5"/>',
          f'<rect class="o" x="{bx}" y="{y}" width="{w + wo:.1f}" height="10" rx="5"/>' if wo else "",
          f'<rect class="f" x="{bx}" y="{y}" width="{w:.1f}" height="10" rx="5"/>' if w else "",
          f'<text class="m" x="{W}" y="{y + 9}" font-size="12" text-anchor="end">{ph["done"] + ph["opt_done"]}/{all_}</text>']
s.append("</svg>")
(OUT / "progress.svg").write_text("\n".join(s), encoding="utf-8")
print(f"built _site: {stats['done']}/{stats['total']} done, streak {streak}")
