---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-09    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 8 · LeetCode 160 · Intersection of Two Linked Lists

- [LeetCode 160](https://leetcode.com/problems/intersection-of-two-linked-lists/)
- [Carl's article](https://programmercarl.com/面试题02.07.链表相交.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/面试题02.07.链表相交.md)

## Approach

涉及到两个指针比较，那么就需要把两个指针调整到同一个步调上，也就是一个指针要先走
指针A永远指向两个里面最长的List

## Code

```java
public class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        int lenA = 0;
        int lenB = 0;
        ListNode curA = headA;
        ListNode curB = headB;
        while (curA != null) {
            curA = curA.next;
            lenA++;
        }
        while (curB != null) {
            curB = curB.next;
            lenB++;
        }
        curA = headA;
        curB = headB;
        if (lenB > lenA) {
            int tempLen = lenA;
            lenA = lenB;
            lenB = tempLen;
            ListNode tempNode = curA;
            curA = curB;
            curB = tempNode;
        }
        int gap = lenA - lenB;
        while (gap > 0) {
            curA = curA.next;
            gap--;
        }
        while (curA != null) {
            if (curA == curB)
                return curA;
            curA = curA.next;
            curB = curB.next;
        }
        return null;
    }
}
```

- Time complexity: O(n+m)
- Space complexity: O(1)

## Pitfalls / Takeaways

2026-12-09：看了随想录文章写了一下，有卡点也是看了源码

## Review Log

<!-- On each re-solve, append: date + where you got stuck this time -->
