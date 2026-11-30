# LeetCode Journey

![Progress](https://lexiecodingwithcat.github.io/leetcode-journey/progress.svg)

📊 **Dashboard:** https://lexiecodingwithcat.github.io/leetcode-journey/

One problem a day, following the [programmercarl.com](https://programmercarl.com) roadmap, with Sundays for review. 164 problems in Java, starting 2026-12-01.

## Daily workflow

1. Open the dashboard. The "Up next" card is today's problem.
2. Fill in the matching note under `notes/` (approach, code, takeaways). Templates are already generated.
3. Change `status: todo` at the top of the file to `status: done`. If you haven't fully mastered it, use `redo` and the dashboard marks it "To redo".
4. Commit and push:

   ```bash
   git add -A && git commit -m "Day 1: 704 Binary Search" && git push
   ```

GitHub Actions rebuilds the dashboard on every push; it updates within a minute or two.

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
