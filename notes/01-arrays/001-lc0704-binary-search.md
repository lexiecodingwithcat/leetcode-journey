---
status: done        # todo / done / redo (solved, but needs another pass)
date: 2026-11-30    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes: 4          # time spent (minutes)
rating: 1           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-01, 2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 1 · LeetCode 704 · Binary Search

- [LeetCode 704](https://leetcode.com/problems/binary-search/)
- [Carl's article](https://programmercarl.com/0704.二分查找.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0704.二分查找.md)

## Approach

sorted array -> two pointers
always compre the target value with median
update the median inside the while loop
while (left <= right) pay attention to the edge case

## Code

```java
class Solution {
    public int search(int[] nums, int target) {
        int left = 0;
        int right = nums.length-1;
        int middle;
        while(left <= right){
            middle = (left + right) / 2;
            if(nums[middle] == target) return middle;
            if(nums[middle] < target){
                left = middle + 1;
            }
            if(nums[middle]>target){
                right = middle - 1;
            }
        }
        return -1;


    }
}
```

- Time complexity:
- Space complexity:

## Pitfalls / Takeaways

-

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
