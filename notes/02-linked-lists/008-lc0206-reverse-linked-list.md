---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-05    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-06]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 7 · LeetCode 206 · Reverse Linked List

- [LeetCode 206](https://leetcode.com/problems/reverse-linked-list/)
- [Carl's article](https://programmercarl.com/0206.翻转链表.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0206.翻转链表.md)

## Approach

初始化dummyHead，也就是prev的时候直接赋值null，因为它就是tail指向的节点

如果要遍历到最后一个节点则 cur != null； 如果要删除就是遍历到倒数第二个，也就是cur.next != null

1.先保存cur.next
2.将cur指向prev cur.next = prev;
3. 向前移动cur和prev 
prev = cur;
cur = temp;

## Code

```java
class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode prev = null;
        ListNode cur = head;

        while (cur != null) {
            ListNode temp = cur.next;
            cur.next = prev;
            prev = cur;
            cur = temp;
        }
        return prev;
    }
}
```

- Time complexity: O(n)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-05：reverse的时候 prev, cur, temp非常晕
2026-12-06：现在思路清晰了，但是细节需要注意，比如prev = null 而不是实例化一个node，另外就是prev没有.next所以也不需要prev.next = head
