---
tags: [arrays, binary search, template]
---

# Binary Search: Choosing the Interval

The core idea of the first problem: **pick the interval first; the loop condition and the boundary updates must match it.**

| | Closed `[left, right]` | Half-open `[left, right)` |
|---|---|---|
| Init | `right = n - 1` | `right = n` |
| Loop condition | `while (left <= right)` | `while (left < right)` |
| `nums[mid] > target` | `right = mid - 1` | `right = mid` |
| `nums[mid] < target` | `left = mid + 1` | `left = mid + 1` |

```java
int left = 0, right = nums.length - 1;          // [left, right]
while (left <= right) {
    int mid = left + ((right - left) >> 1);     // avoids overflow of left + right
    if (nums[mid] > target) right = mid - 1;
    else if (nums[mid] < target) left = mid + 1;
    else return mid;
}
return -1;
```

> This is an example entry; delete it or replace it with your own summary.
