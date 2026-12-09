---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-01    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 2           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-02, 2026-12-08]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 2 (optional) · LeetCode 26 · Remove Duplicates from Sorted Array

- [LeetCode 26](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- Optional extension of Day 2 · LeetCode 27 · Remove Element (recommended in [Carl's article](https://programmercarl.com/0027.移除元素.html))

## Approach

slowIndex 是下一个可以写入的位置，[0, slowIndex) 这一段是已经去好重的结果。
fastIndex 负责往前扫，遇到新数字就放到 slowIndex 的位置
注意第一个一定是unique的

## Code

```java
class Solution {
    public int removeDuplicates(int[] nums) {
        int slowIndex = 1;
        for(int fastIndex = 1; fastIndex < nums.length; fastIndex++){
            if(nums[fastIndex - 1] != nums[fastIndex]){
                nums[slowIndex] = nums[fastIndex];
                slowIndex++;
            }
        }
        return slowIndex;
    }
}
```

- Time complexity: O(log n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-01：第一个一定是unique的，所以快慢指针都应该从index =1开始

2026-12-02：所有的remove 条件都是当fast不等于目标值时

2026-12-09：忘记两个pointer应该从第一个开始，第一个永远unique
