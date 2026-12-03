---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-11-30    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-01, 2026-12-02]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 3 · LeetCode 977 · Squares of a Sorted Array

- [LeetCode 977](https://leetcode.com/problems/squares-of-a-sorted-array/)
- [Carl's article](https://programmercarl.com/0977.有序数组的平方.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0977.有序数组的平方.md)

## Approach

tow pointers的题目要记得while(left<=right)

原来的nums 数组左右两边比较，谁的平方大谁就放进去新的array

## Code

```java
class Solution {
    public int[] sortedSquares(int[] nums) {
        int left = 0;
        int right = nums.length - 1;
        int[] sorted = new int[nums.length];
        int k = nums.length - 1;
        while (left <= right) {
            if (nums[right] * nums[right] > nums[left] * nums[left]) {
                sorted[k] = nums[right] * nums[right];
                right--;
            }else{
                sorted[k] = nums[left] * nums[left];
                left++;
            }
            k--;
        }
        return sorted;
    
}
}
```

- Time complexity: O(n)
- Space complexity: O(n)

## Pitfalls / Takeaways

-

## Review Log

2026-11-30：thought about insertion sort, but should always look for the max
2026-12-01：记得思路是寻找最大的，但是循环的时候有点分不清楚用for 还是while，忘记写k--
