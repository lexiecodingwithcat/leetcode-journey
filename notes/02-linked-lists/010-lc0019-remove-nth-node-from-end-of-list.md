---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-07    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-08, 2026-12-09]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 8 · LeetCode 19 · Remove Nth Node From End of List

- [LeetCode 19](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
- [Carl's article](https://programmercarl.com/0019.删除链表的倒数第N个节点.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0019.删除链表的倒数第N个节点.md)

## Approach

核心就是快指针要比慢指针多走n+1步直到快指针是null，这样慢指针就停在了要删除的节点的前一个

## Code

```java
/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        ListNode dummy = new ListNode();
        dummy.next = head;
        ListNode fast = dummy;
        ListNode slow = dummy;
        for (int i = 0; i < n + 1; i++) {
            fast = fast.next;
        }
        while (fast != null) {
            fast = fast.next;
            slow = slow.next;
        }
        slow.next = slow.next.next;
        return dummy.next;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-07：听完课第一次写，但是for里面的i<n+1搞错，如果写成i<=n+1的话又进入循环，slow指向的就是要删除的那个节点而不是前一个
2026-12-08：应该是等fast != null 的时候也就是fast要到最后一个节点
