---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-09    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 9 · LeetCode 142 · Linked List Cycle II

- [LeetCode 142](https://leetcode.com/problems/linked-list-cycle-ii/)
- [Carl's article](https://programmercarl.com/0142.环形链表II.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0142.环形链表II.md)

## Approach

fast指针每次走两步，slow指针每次走一步，相对速度是1，所以fast是在套圈的情况下小布快跑追慢指针

如果是一条线，没有环，两个指针不会相遇

两个指针相遇之后，开始找最开始能够相遇的位置

## Code

```java

```

- Time complexity:
- Space complexity:

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
