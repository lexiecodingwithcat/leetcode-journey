---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-11-30    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers, sliding window]  # e.g. [two pointers, edge cases]
reviews: [2026-12-01]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 4 · LeetCode 209 · Minimum Size Subarray Sum

- [LeetCode 209](https://leetcode.com/problems/minimum-size-subarray-sum/)
- [Carl's article](https://programmercarl.com/0209.长度最小的子数组.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0209.长度最小的子数组.md)

## Approach

滑动窗口右边稳定加1，左边根据target和sum的值来滑动

## Code

```java
class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int left = 0;
        int sum = 0;
        int result = Integer.MAX_VALUE;
        for(int right = 0; right < nums.length; right++){
            sum += nums[right];
            while(sum >= target){
                result = Math.min(result, right - left + 1);
                sum-=nums[left];
                left++;
            }
        }
        return result == Integer.MAX_VALUE ? 0: result;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(n)

## Pitfalls / Takeaways

-

## Review Log

2026-12-01：想到了是滑动窗口和用for来控制右边界，但是没有想到result = math.min来不断更新最短的区间，另外在右边界滑动的循环里，需要不断调整左边界，左边界不是固定的，所以左边界需要用while
