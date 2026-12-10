---
status: done        # todo / done / redo (solved, but needs another pass)
date: 2026-12-07    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 2           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-08, 2026-12-09]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 7 · LeetCode 24 · Swap Nodes in Pairs

- [LeetCode 24](https://leetcode.com/problems/swap-nodes-in-pairs/)
- [Carl's article](https://programmercarl.com/0024.两两交换链表中的节点.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0024.两两交换链表中的节点.md)

## Approach

依然需要初始化一个dummy，注意while检查需要cover偶数和奇数的情况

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
    public ListNode swapPairs(ListNode head) {
        ListNode dummy = new ListNode();
        dummy.next = head;
        ListNode cur = dummy;
        while(cur.next != null && cur.next.next != null){
            ListNode temp = cur.next.next.next;
            ListNode temp1 = cur.next;
            cur.next = cur.next.next;
            cur.next.next = temp1;
            temp1.next = temp;
            cur = cur.next.next;
        }
        return dummy.next;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-07：看视频之后独立写对
