---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-02    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers, sliding window]  # e.g. [two pointers, edge cases]
reviews: [2026-12-03]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 4 (optional) · LeetCode 904 · Fruit Into Baskets

- [LeetCode 904](https://leetcode.com/problems/fruit-into-baskets/)
- Optional extension of Day 4 · LeetCode 209 · Minimum Size Subarray Sum (recommended in [Carl's article](https://programmercarl.com/0209.长度最小的子数组.html))

## Approach

求满足条件的最长子数组 也就是滑动窗口的变体 -> 找一个最长的连续子数组，里面最多只有两种不同的数字。
right负责把水果加到篮子里，left负责扔掉水果
在水果种类大于2的时候开始left指向的那个树的水果，扔一个，left要走一下；如果扔到这个水果变成0就需要把这个种类删掉

## Code

```java
class Solution {
    public int totalFruit(int[] fruits) {
        int right = 0;
        int left = 0;
        int maxLen = 0;
        Map<Integer, Integer> map = new HashMap<>();
        while (right < fruits.length) {
            map.put(fruits[right], map.getOrDefault(fruits[right], 0) + 1);
            while (map.size() > 2) {
                map.put(fruits[left], map.get(fruits[left]) - 1);
                if (map.get(fruits[left]) == 0) {
                    map.remove(fruits[left]);
                }
                left++;

            }
            maxLen = Math.max(maxLen, right - left + 1);
            right++;
        }
        return maxLen;
    }

}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-02：要学会把题目翻译成本质；注意get时候的空指针处理；注意要检查循环内每个指针是否更新；注意外层循环走right就行

2026-12-04：整体思路是有的，但是没有更新双指针，也没有maxLen的概念

2026-12-09：语法问题： `Map<Integer, Integer> basket = new HashMap<>();`
