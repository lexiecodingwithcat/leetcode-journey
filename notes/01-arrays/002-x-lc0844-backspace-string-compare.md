---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-02    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 2 (optional) · LeetCode 844 · Backspace String Compare

- [LeetCode 844](https://leetcode.com/problems/backspace-string-compare/)
- Optional extension of Day 2 · LeetCode 27 · Remove Element (recommended in [Carl's article](https://programmercarl.com/0027.移除元素.html))

## Approach

<!-- In your own words: what is the key insight, and why does it work? -->

## Code

```java
class Solution {
    public boolean backspaceCompare(String s, String t) {
        String s1 = remove(s);
        String t1 = remove(t);
        return s1.equals(t1);
    }

    public String remove(String str) {
        char[] chars = str.toCharArray();
        int slow = 0;
        for (int fast = 0; fast < chars.length; fast++) {
            if (chars[fast] == '#') {
                if (slow > 0) {
                    slow--;
                }
            } else {
                chars[slow] = chars[fast];
                slow++;
            }
        }
        return new String(chars, 0, slow);
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

2026-12-02：对于remove不太熟练，思考的时候可以想slow指向的是新数组的要抄写的位置。题目很tricky，想不到。
2026-12-03：做对啦！

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
