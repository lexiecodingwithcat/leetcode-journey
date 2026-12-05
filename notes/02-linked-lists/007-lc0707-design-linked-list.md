---
status: todo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-05    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 7 · LeetCode 707 · Design Linked List

- [LeetCode 707](https://leetcode.com/problems/design-linked-list/)
- [Carl's article](https://programmercarl.com/0707.设计链表.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0707.设计链表.md)

## Approach

<!-- In your own words: what is the key insight, and why does it work? -->

## Code

```java
class MyLinkedList {
    class Node{
        int val;
        Node next;
        public Node(int val){
            this.val = val;
        }
    }

    private Node dummy;
    private int size;

    public MyLinkedList() {
        dummy = new Node(0);
        size = 0;
    }

    public int get(int index) {
        if (index < 0 || index > size - 1) {
            return -1;
        }
        Node cur = dummy;
        for (int i = 0; i <= index; i++) {
            cur = cur.next;
        }
        return cur.val;

    }

    public void addAtHead(int val) {
        Node newNode = new Node(val);
        newNode.next = dummy.next;
        dummy.next = newNode;
        size++;
    }

    public void addAtTail(int val) {
        Node newNode = new Node(val);
        Node cur = dummy;
        for (int i = 0; i < size; i++) {
            cur = cur.next;
        }
        cur.next = newNode;
        size++;
    }

    public void addAtIndex(int index, int val) {
        if (index < 0 || index > size) {
            return;
        }
        Node cur = dummy;
        Node newNode = new Node(val);
        for (int i = 0; i < index; i++) {
            cur = cur.next;
        }
        newNode.next = cur.next;
        cur.next = newNode;
        size++;

    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index > size) {
            return;
        }
        Node cur = dummy;
        for (int i = 0; i < index; i++) {
            cur = cur.next;
        }
        cur.next = cur.next.next;
        size--;
    }
}
```

- Time complexity:
- Space complexity:

## Pitfalls / Takeaways

-

## Review Log

2026-12-05：总是会忘记要先创建Node class，而且边界处理的不好，特别是get(int index)
