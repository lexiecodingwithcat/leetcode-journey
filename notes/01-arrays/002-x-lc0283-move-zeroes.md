---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-02    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 2 (optional) · LeetCode 283 · Move Zeroes

- [LeetCode 283](https://leetcode.com/problems/move-zeroes/)
- Optional extension of Day 2 · LeetCode 27 · Remove Element (recommended in [Carl's article](https://programmercarl.com/0027.移除元素.html))

## Approach

right pointer looks for non-zero interger and swap with the left pointer

## Code

```java
class Solution {
    public void moveZeroes(int[] nums) { 
        int left = 0;

        for(int right = 0; right < nums.length; right++){
            if(nums[right]!=0){
                int temp = nums[right];
                nums[right] = nums[left];
                nums[left] = temp;
                left++;
            }
        }
        
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-02：能够想到是用双指针，但是想的是两个指针一前一后
2026-12-03：做对啦
