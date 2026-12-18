---
status: redo        # todo / done / redo (solved, but needs another pass)
date: 2026-12-17    # completion date YYYY-MM-DD; leave empty to use the date of the commit that changed status
minutes:            # time spent (minutes)
rating: 3           # 1 = solved alone, 2 = needed a hint, 3 = needed the solution
tags: []            # e.g. [two pointers, edge cases]
reviews: []         # dates you reviewed it (spaced repetition), e.g. [2026-12-02]
extras: []          # optional extensions you finished, e.g. [lc35, r1]
---

# Day 9 (optional) · LeetCode 49 · Group Anagrams

- [LeetCode 49](https://leetcode.com/problems/group-anagrams/)
- Optional extension of Day 9 · LeetCode 242 · Valid Anagram (recommended in [Carl's article](https://programmercarl.com/0242.有效的字母异位词.html))

## Approach

最重要的是要想清楚怎么选择key，不可以用加法因为a+b的数值等于b+c
所以key最好就是用数组去计算每个字母出现的次数，然后转成字符串

## Code

```java
class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> map = new HashMap<>();
        for(String s: strs){
            int[] count = new int[26];
            for(char c: s.toCharArray()){
                count[c-'a']++;
            }
            //convert to string as key
            String key = Arrays.toString(count);

            //create new key if not exist
            if(!map.containsKey(key)){
                map.put(key, new ArrayList<>());
            }
            map.get(key).add(s);
            
        }
        return new ArrayList<>(map.values());
    }
}
```

- Time complexity:
- Space complexity: O(1)

## Review Log

2026-12-17：看了讲解，大概理解，很多语法不行，抄了一下代码
