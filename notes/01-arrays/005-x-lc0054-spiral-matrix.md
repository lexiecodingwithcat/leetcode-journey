---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-05    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 2           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: [two pointers]  # e.g. [two pointers, edge cases]
reviews: [2026-12-06]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 5 (optional) · LeetCode 54 · Spiral Matrix

- [LeetCode 54](https://leetcode.com/problems/spiral-matrix/)
- Optional extension of Day 5 · LeetCode 59 · Spiral Matrix II (recommended in [Carl's article](https://programmercarl.com/0059.螺旋矩阵II.html))

## Approach

和59异曲同工，但是59是正方形，所以不存在row和cols之间不相等的时候，但是这个题目要考虑。
还有就是转完一圈之后，中间部分剩下一列或者一行，而不是一个element。

## Code

```java
class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        int rows = matrix.length;
        int cols = matrix[0].length;
        List<Integer> list = new ArrayList<>();
        int startX = 0;
        int startY = 0;
        int offset = 1;
        int loop = Math.min(rows, cols) / 2;
        int x;
        int y;
        while (loop > 0) {
            x = startX;
            y = startY;
            for (; y < cols - offset; y++) {
                list.add(matrix[x][y]);
            }
            for (; x < rows - offset; x++) {
                list.add(matrix[x][y]);
            }
            for (; y > startY; y--) {
                list.add(matrix[x][y]);
            }
            for (; x > startX; x--) {
                list.add(matrix[x][y]);
            }
            loop--;
            offset++;
            startX++;
            startY++;
        }

        if (Math.min(rows, cols) % 2 == 1) {
            if (rows <= cols) {
                for (int y2 = startY; y2 <= cols - offset; y2++) {
                    list.add(matrix[startX][y2]);
                }
            } else {
                for (int x2 = startX; x2 <= rows - offset; x2++) {
                    list.add(matrix[x2][startY]);
                }
            }
        }
        return list;

    }
}
```

- Time complexity:
- Space complexity:

## Pitfalls / Takeaways

-

## Review Log

2026-12-05：能够把spiral的框架写出来，但是面对只有一行或者只有一列的matrix失败，且没有注意到是长方形
