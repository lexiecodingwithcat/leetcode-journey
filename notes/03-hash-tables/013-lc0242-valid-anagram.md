---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-10    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: [2026-12-11]  # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 9 · LeetCode 242 · Valid Anagram

- [LeetCode 242](https://leetcode.com/problems/valid-anagram/)
- [Carl's article](https://programmercarl.com/0242.有效的字母异位词.html)
- [Article on GitHub](https://github.com/youngyangyang04/leetcode-master/blob/master/problems/0242.有效的字母异位词.md)

## Approach

在特定集合中找一个元素是否存在的时候要想到hash table

hash要思考：数组，set，map

records[s.charAt(i) - 'a']++; 主要是为了映射成一个Index

## Code

```java
class Solution {
    public boolean isAnagram(String s, String t) {
        int[] records = new int[26];
        for (int i = 0; i < s.length(); i++) {
            records[s.charAt(i) - 'a']++;
        }
        for (int j = 0; j < t.length(); j++) {
            records[t.charAt(j) - 'a']--;
        }
        for(int k=0; k<records.length; k++){
            if(records[k] != 0){
                return false;
            }
        }
        return true;
    }
}
```

- Time complexity:
- Space complexity:

## Review Log

2026-12-10：第一次看视频+参考代码写
2026-12-14：做对了，但是忘记循环第二个string的时候应该是--
