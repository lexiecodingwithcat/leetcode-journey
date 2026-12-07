---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-05    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-06]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 6 · LeetCode 203 · Remove Linked List Elements

- [LeetCode 203](https://leetcode.com/problems/remove-linked-list-elements/)
- [Carl's article](https://programmercarl.com/0203.移除链表元素.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0203.移除链表元素.md)

## Approach

List最重要的是要想到dummyHead，因为链表删除依赖的是“必须找到要删除节点的前一个节点” ，而head本身没有前面的节点，所以不用dummyHead的话需要单独写一段。
还有就是dummyHead.next = head; 之后不需要把head再赋值给dummy，因为它本身就不是head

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
    public ListNode removeElements(ListNode head, int val) {
        ListNode dummyHead = new ListNode();
        dummyHead.next = head;

        ListNode cur = dummyHead;
        while (cur.next != null) {
            if (cur.next.val == val) {
                cur.next = cur.next.next;
            } else {
                cur = cur.next;
            }
        }
        return dummyHead.next;

    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-05：忘记了dummyHead这个处理方式
2026-12-06：能够写出大部分，但是当cur.next!=val的时候才会cur = cur.next；还有就是return 要return dummy.next；因为本身这个head是传进来的参数，是死的
