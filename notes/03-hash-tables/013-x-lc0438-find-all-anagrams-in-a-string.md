---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-17    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [sliding window]  # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 9 (optional) · LeetCode 438 · Find All Anagrams in a String

- [LeetCode 438](https://leetcode.com/problems/find-all-anagrams-in-a-string/)
- Optional extension of Day 9 · LeetCode 242 · Valid Anagram (recommended in [Carl's article](https://programmercarl.com/0242.有效的字母异位词.html))

## Approach

想到了滑动窗口，但是没想到怎么把窗口长度保持不变

## Code

```java
class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        int[] record = new int[26];
        int[] count = new int[26];
        List<Integer> list = new ArrayList<>();
        int len = p.length();

        for (int i = 0; i < len; i++) {
            record[p.charAt(i) - 'a']++;
        }
        for (int right = 0; right < s.length(); right++) {
            count[s.charAt(right) - 'a']++;

            if (right >= len) {
                count[s.charAt(right - len) - 'a']--;
            }

            if(Arrays.equals(count,record)){
                list.add(right-len+1);
            }
        }
        return list;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Review Log

2026-12-17：想到了滑动窗口，但是没想到怎么保持长度
