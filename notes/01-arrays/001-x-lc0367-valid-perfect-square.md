---
status: done        # todo / done / redo (solved, but needs another pass)
date: 2026-12-01    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 1           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers, binary search]  # e.g. [two pointers, edge cases]
reviews: [2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 1 (optional) · LeetCode 367 · Valid Perfect Square

- [LeetCode 367](https://leetcode.com/problems/valid-perfect-square/)
- Optional extension of Day 1 · LeetCode 704 · Binary Search (recommended in [Carl's article](https://programmercarl.com/0704.二分查找.html))

## Approach

是69 Sqrt(x) 的一个变体

## Code

```java
class Solution {
    public boolean isPerfectSquare(int num) {
        int left = 0;
        int right = num;
        int ans = 0;
        while(left <= right){
            int middle = left + (right-left)/2;
            if((long) middle* middle <= num){
                ans = middle;
                left = middle + 1;
            }else{
                right = middle -1;
            }
        }
        if((long)ans*ans == num){
            return true;
        }else{
            return false;
        }
    }
}
```

- Time complexity: O(log n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
