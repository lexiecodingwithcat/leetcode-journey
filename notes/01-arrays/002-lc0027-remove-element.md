---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-11-30    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 2           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-01, 2026-12-02]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 2 · LeetCode 27 · Remove Element

- [LeetCode 27](https://leetcode.com/problems/remove-element/)
- [Carl's article](https://programmercarl.com/0027.移除元素.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0027.移除元素.md)

## Approach

use slow and fast index
slow index -> the next write place 指向下一个要写入的位置
fast index -> the element need to be kept 往前找到要保留的元素

题目要求原地修改，评测看的是 nums 的前 k 个元素，不能写到新数组，创建新数组会使得space变成o(n)
slow ≤ fast 一直成立，所以直接覆盖原数组是安全的，因为每个loop, fast一定往前+1，而slow则最多+1

## Code

```java
class Solution {
    public int removeElement(int[] nums, int val) {
        int slow = 0;

        for(int fastIndex = 0; fastIndex < nums.length; fastIndex++){
            if(nums[fastIndex] != val){
                nums[slow] = nums[fastIndex];
                slow++;
            }
        }
        return slow;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-11-30: created a new array instead of changing the original array, needed hints for slow and fast pointers
2026-12-01: 犯了同样的错误，不需要创建新的array，因为快指针一定更快，所以直接覆盖就好了，验证的时候也是会验证原数组，不需要有额外的size，因为slowIndex指向的就是删除过的数组的长度
2026-12-02：要分清楚两个指针分别找什么，快指针找要保留的，用保留的去覆盖要删除的，也就是慢指针的位置
