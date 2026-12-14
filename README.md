# LeetCode Journey

![Progress](https://lexiecodingwithcat.github.io/leetcode-journey/progress.svg)

📊 **Dashboard:** https://lexiecodingwithcat.github.io/leetcode-journey/

Following the [programmercarl.com](https://programmercarl.com) roadmap in Java, with Sundays for review. 150 problems, starting 2026-12-01: one a day for Days 1–5, then **two a day** from Day 6 (2026-12-07), finishing on Day 78 (2027-03-01).

## Daily workflow

### On the dashboard (no git needed)

1. Open the dashboard. The **Today** panel lists today's problems.
2. Click the problem, then **Edit**. Set the status, paste your code, and write your approach and takeaways.
3. Click **Save** (or press Ctrl/Cmd + S). The note is committed straight to this repo, and the dashboard rebuilds within a minute or two.

Code blocks have a **Copy** button, both in the editor and when reading a note. The Knowledge tab has **+ New entry** for general notes.

**One-time setup:** the first time you click Edit, the page asks for a GitHub token so it can commit for you:

1. Create a [fine-grained token](https://github.com/settings/personal-access-tokens/new).
2. Repository access → **Only select repositories** → `leetcode-journey`.
3. Under Permissions, click **+ Add permissions**, pick **Contents**, and set it to **Read and write**. Nothing else (the automatic Metadata: Read-only is fine).
4. Paste it into the dialog. It is stored only in that browser; **Disconnect** removes it.

Set an expiration you're comfortable with; when it expires, the page asks for a new one.

### Daily reviews (spaced repetition)

The **Today** panel lists today's new problems and the old problems due for review. Each problem comes back for review **1, 2, 4, 7, 15 and 30 days** after you first meet it: its scheduled day, or the day you solved it if that was earlier. Reviews are scheduled **whatever the problem's status**, even if you haven't solved it yet. Tick the box after reviewing; the date is saved to the note's `reviews:` list. Each review **stays on the day it is due**; nothing carries over. If you miss one, go back to that day with ‹ and tick it there (it is saved under that day), and the Today panel links to earlier days that still have unticked reviews. Use ‹ › to look back at what you did on earlier days or to preview upcoming days.

**Missed days shift the plan.** Each date in the plan is one plan day: its new problems plus the reviews due on it. A day is finished when both are done. If you fall behind, the Today panel shows the earliest unfinished day (for example "Today · Mon, Dec 14 · plan for Thu, Dec 10"), and every later day moves back by the same amount; the "vs. schedule" card shows the shift and the new end date. Finish that day and the next one comes up. **Move on without the rest** marks a day finished even if some of its reviews are unticked; that's saved as `settled_through` in `progress.json`, and days up to that date never hold you back.

Anything you finish on a day that isn't that day's planned problem (working ahead, catching up, or an optional problem from another day) is listed under **Also done today** for that day. Change the intervals with `review_intervals` in `plan.json`.

### Optional extensions

Where Carl's article recommends related problems, they're added as **optional problems** (18 in total). Each one has its own note in the same folder as its parent (e.g. `notes/01-arrays/001-x-lc0035-search-insert-position.md`) and works exactly like a regular problem: status, date, time, rating, approach, code and takeaways, edited from the dashboard. They appear under their parent in the problem list (filter with **Optional**) and in the Today panel. Once solved, they join the review schedule, counted from the day you solved them. They don't count toward the 150-problem plan; the Solved card shows them separately.

The **Hard** problems from Carl's roadmap (11 on LeetCode, plus 3 Kamacoder graph problems that are Hard as their LeetCode versions) are optional problems too, attached to the problem just before them, so they don't take a day of the plan. Do them whenever you like.

Where the article has an "extension" discussion section, it's listed as an **optional reading** with a checkbox; finished readings are saved to the parent note's `extras:` list.

### Difficulty and companies

Every problem shows its LeetCode difficulty, and its note shows which companies have asked it (biggest companies first; click one to filter the list). Filter the problem list by difficulty or company, or type a company name in the search box. Kamacoder problems use their LeetCode equivalent where there is one.

Company tags come from the community-maintained [leetcode-company-wise-problems](https://github.com/liquidslr/leetcode-company-wise-problems) lists (June 2025), saved in `companies.json`, so treat them as a rough signal. To refresh:

```bash
git clone --depth 1 https://github.com/liquidslr/leetcode-company-wise-problems /tmp/cw
```

```bash
python3 scripts/companies.py /tmp/cw
```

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
reviews: [2026-12-02, 2026-12-03]   # filled in by the Today panel
extras: [lc35, r1]                 # optional extensions you finished
```

## Layout

| Path | Purpose |
|---|---|
| `plan.json` | The 150-problem roadmap: order, study day (`day`) and links. Change `start_date` to shift the schedule; `rest_weekdays` are rest days (0 = Sunday) |
| `companies.json` | Difficulty and companies per LeetCode problem, generated by `scripts/companies.py` |
| `notes/` | One note per problem, in 11 folders by topic; optional problems are the `NNN-x-…` files |
| `knowledge/` | General lessons: templates, Java APIs, pitfalls. Any new `.md` here shows up on the dashboard's Knowledge tab |
| `site/index.html` | The dashboard page |
| `scripts/build.py` | Computes progress and builds `_site/` (dashboard data, README progress image) |
| `scripts/init_notes.py` | Creates any missing note templates from `plan.json` (never overwrites existing files) |

## Local preview

```bash
python3 scripts/build.py && python3 -m http.server -d _site 8000
```

Then open http://localhost:8000.
