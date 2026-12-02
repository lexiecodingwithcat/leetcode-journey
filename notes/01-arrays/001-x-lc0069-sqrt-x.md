---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-01    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers, binary search]  # e.g. [two pointers, edge cases]
reviews: [2026-12-02]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 1 (optional) · LeetCode 69 · Sqrt(x)

- [LeetCode 69](https://leetcode.com/problems/sqrtx/)
- Optional extension of Day 1 · LeetCode 704 · Binary Search (recommended in [Carl's article](https://programmercarl.com/0704.二分查找.html))

## Approach

找最大的整数 k，满足 k * k <= x

所以当 k * k<=x，要暂时记录答案，然后左指针继续向右探，让 k * k 无线接近x

注意x * x要做type casting (long) x * x

## Code

```java
class Solution {
    public int mySqrt(int x) {
        int left = 0;
        int right = x;
        int ans = 0;
        while (left <= right) {
            int mid = left + (right-left) / 2;
            long sqr = (long) mid * mid;
            if (sqr <= x) {
                //记录可能的答案
                ans = mid;
                left = mid + 1; // 往右找更大的
            } else {
                right = mid - 1; //太大，继续往左
            }
        }
        return ans;

    }
}
```

- Time complexity: O(log n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-01：想到了使用二分法，但是没有想到要找最大的整数K，让k*k无限接近x
2026-12-02：K*K > x 的时候才right = mid -1;
