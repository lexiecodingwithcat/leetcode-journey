---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-01    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-02, 2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 1 (optional) · LeetCode 34 · Find First and Last Position of Element in Sorted Array

- [LeetCode 34](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
- Optional extension of Day 1 · LeetCode 704 · Binary Search (recommended in [Carl's article](https://programmercarl.com/0704.二分查找.html))

## Approach

二分法，需要两次寻找边界，分别找左边界和右边界

## Code

```java
class Solution {
    public int[] searchRange(int[] nums, int target) {

        int left = findLeftBound(nums, target);
        int right = findRightBound(nums, target);
        return new int[]{left,right};
    }

    public int findRightBound(int[] nums, int target) {
        int idx = -1;
        int right = nums.length - 1;
        int left = 0;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (nums[mid] < target) {
                left = mid + 1;
            } else if (nums[mid] > target) {
                right = mid - 1;
            } else {
                idx = mid;
                left = mid + 1;
            }
        }
        return idx;
    }

    public int findLeftBound(int[] nums, int target) {
        int idx = -1;
        int right = nums.length - 1;
        int left = 0;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (nums[mid] < target) {
                left = mid + 1;
            } else if (nums[mid] > target) {
                right = mid - 1;
            } else {
                idx = mid;
                right = mid - 1; //压缩左边的边界
            }
        }
        return idx;
    }
}
```

- Time complexity: O(log n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-01: 能够知道mid=target的时候，要分别往左和往右去探边界，但是没有想到怎么压缩边界
2026-12-02：能想到要分开确定左边界和有边界，但是当Mid = target的时候忘记再次压缩边界
