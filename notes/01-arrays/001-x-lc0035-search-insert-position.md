---
status: done        # todo / done / redo (solved, but needs another pass)
date: 2026-12-01    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes: 5          # time spent (minutes)
rating: 1           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-02, 2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 1 (optional) · LeetCode 35 · Search Insert Position

- [LeetCode 35](https://leetcode.com/problems/search-insert-position/)
- Optional extension of Day 1 · LeetCode 704 · Binary Search (recommended in [Carl's article](https://programmercarl.com/0704.二分查找.html))

## Approach

<!-- In your own words: what is the key insight, and why does it work? -->

## Code

```java
class Solution {
    public int searchInsert(int[] nums, int target) {
        int left = 0;
        int right = nums.length - 1;
        while (left <= right) {
            int middle = (left + right) / 2;
            if(nums[middle]< target){
                left = middle + 1;
            }else if(nums[middle] > target){
                right = middle -1;
            }else{
                return middle;
            }
        }
        return right + 1;
    }
}
```

- Time complexity: O(log n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
