---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-03    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-04]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 5 · LeetCode 59 · Spiral Matrix II

- [LeetCode 59](https://leetcode.com/problems/spiral-matrix-ii/)
- [Carl's article](https://programmercarl.com/0059.螺旋矩阵II.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0059.螺旋矩阵II.md)

## Approach

要遵循左闭右开，循环不变量。还要注意奇数的时候补上最中间的数。

## Code

```java
class Solution {
    public int[][] generateMatrix(int n) {
        int[][] matrix = new int[n][n];
        //左闭右开，所以每行每列最后一个不管
        int offset = 1; //每条少走多少
        int count = 1;
        int loop = n / 2;
        int x;
        int y;
        int startX = 0;
        int startY = 0;
        while (loop > 0) {
            //横向左
            x = startX;
            y = startY;
            for (; y < n - offset; y++) {
                matrix[x][y] = count;
                count++;
            }
            for (; x < n - offset; x++) {
                matrix[x][y] = count;
                count++;
            }
            for (; y > startY; y--) {
                matrix[x][y] = count++;
            }
            for (; x > startX; x--) {
                matrix[x][y] = count++;
            }
            //一圈结束
            startX++;
            startY++;
            loop--;
            offset++;
        }
        //如果是奇数，还要填上最中间的一个点
        if(n % 2 == 1){
            matrix[n / 2][n / 2] = count;
        }
        return matrix;
    }
}
```

- Time complexity: O(n²)
- Space complexity: O(1)

## Pitfalls / Takeaways

-

## Review Log

2026-12-03：没什么思路 大概就记得要用Matrix
2026-12-04：count应该从1开始
