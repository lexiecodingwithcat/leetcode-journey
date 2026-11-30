---
tags: [Java, cheat sheet]
---

# Java API Cheat Sheet

> Example entry: keep adding to it as you go.

| Purpose | Recommended | Notes |
|---|---|---|
| Stack | `Deque<Integer> st = new ArrayDeque<>();` `push / pop / peek` | Avoid `Stack` (synchronized, slow) |
| Queue | `Deque<Integer> q = new ArrayDeque<>();` `offer / poll / peek` | |
| Heap | `new PriorityQueue<>((a, b) -> b - a)` | Min-heap by default; `Integer.compare` avoids overflow in comparators |
| Hash counting | `map.merge(k, 1, Integer::sum)` / `map.getOrDefault(k, 0)` | |
| Char counting | `int[] cnt = new int[26]; cnt[c - 'a']++;` | Faster than a HashMap |
| String building | `StringBuilder sb` → `sb.reverse()`, `sb.toString()` | |
| Sorting | `Arrays.sort(arr)`; 2D: `Arrays.sort(a, (x, y) -> x[0] - y[0])` | |
| List to array | `list.toArray(new int[0][])` | Common in interval-merging problems |
| Collecting backtracking results | `res.add(new ArrayList<>(path))` | Always copy |
| Kamacoder input | `Scanner sc = new Scanner(System.in); sc.nextInt()` | Use `BufferedReader` for large input |
