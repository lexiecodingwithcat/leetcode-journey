# LeetCode Journey

![Progress](https://lexiecodingwithcat.github.io/leetcode-journey/progress.svg)

📊 **Dashboard:** https://lexiecodingwithcat.github.io/leetcode-journey/

One problem a day, following the [programmercarl.com](https://programmercarl.com) roadmap, with Sundays for review. 164 problems in Java, starting 2026-12-01.

## Daily workflow

### On the dashboard (no git needed)

1. Open the dashboard. The "Up next" card is today's problem.
2. Click the problem, then **Edit**. Set the status, paste your code, and write your approach and takeaways.
3. Click **Save** (or press Ctrl/Cmd + S). The note is committed straight to this repo, and the dashboard rebuilds within a minute or two.

Code blocks have a **Copy** button, both in the editor and when reading a note. The Knowledge tab has **+ New entry** for general notes.

**One-time setup:** the first time you click Edit, the page asks for a GitHub token so it can commit for you:

1. Create a [fine-grained token](https://github.com/settings/personal-access-tokens/new).
2. Repository access → **Only select repositories** → `leetcode-journey`.
3. Under Permissions, click **+ Add permissions**, pick **Contents**, and set it to **Read and write**. Nothing else (the automatic Metadata: Read-only is fine).
4. Paste it into the dialog. It is stored only in that browser; **Disconnect** removes it.

Set an expiration you're comfortable with; when it expires, the page asks for a new one.

### Or locally with git

Edit the note under `notes/`, change `status: todo` to `done` (or `redo` if it needs another pass), then:

```bash
git pull && git add -A && git commit -m "Day 1: 704 Binary Search" && git push
```

Run `git pull` first if you also save from the dashboard, since those saves are commits too.

### Note front matter

```yaml
status: done      # todo / done / redo
date:             # completion date; leave empty to use the date of the commit that changed status
minutes: 30       # time spent (minutes)
rating: 2         # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [binary search, edge cases]
```

## Layout

| Path | Purpose |
|---|---|
| `plan.json` | The 164-problem roadmap: order and links. Change `start_date` to shift the schedule; `rest_weekdays` are rest days (0 = Sunday) |
| `notes/` | One note per problem, in 11 folders by topic |
| `knowledge/` | General lessons: templates, Java APIs, pitfalls. Any new `.md` here shows up on the dashboard's Knowledge tab |
| `site/index.html` | The dashboard page |
| `scripts/build.py` | Computes progress and builds `_site/` (dashboard data, README progress image) |
| `scripts/init_notes.py` | Creates any missing note templates from `plan.json` (never overwrites existing files) |

## Local preview

```bash
python3 scripts/build.py && python3 -m http.server -d _site 8000
```

Then open http://localhost:8000.
