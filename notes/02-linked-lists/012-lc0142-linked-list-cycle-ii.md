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
public class Solution {
    public ListNode detectCycle(ListNode head) {
        ListNode fast = head;
        ListNode slow = head;
        while (fast != null && fast.next != null) {
            fast = fast.next.next;
            slow = slow.next;
            if (fast == slow) {
                ListNode index1 = fast;
                ListNode index2 = head;
                while (index1 != index2) {
                    index1 = index1.next;
                    index2 = index2.next;
                }
                return index1;
            }
        }
        return null;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Review Log

2026-12-09：fast 每次走两步，就是 fast = fast.next.next。关键是看这一步要访问哪些节点的 .next，显示判断fast不是null，这样就可以走fast.next，然后再判断fast.next是不是null
