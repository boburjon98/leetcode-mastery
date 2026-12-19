"""
3998. Transform Binary String Using Subsequence Sort
https://leetcode.com/problems/transform-binary-string-using-subsequence-sort/

Pattern: Prefix ones + feasible 1-count window
Time: O(n · m)  Space: O(n)
Sorting a subsequence only moves 0s left / 1s right.

EN:
    Operations let 1s drift left past 0s. For each pattern t, track a feasible
    band of how many 1s can sit in every prefix: left grows on forced '1',
    right grows on non-'0' but is capped by s's ones prefix. If left ever
    exceeds right, impossible. At the end, s's total ones must lie in [left,
    right] (after filling '?').

UZ:
Operatsiyalar 1 larni 0 lardan chapga o'tkazadi. Har bir t shablonida har
prefixdagi 1 lar soni uchun [left, right] oralig'ini tutamiz: left majburiy
'1' da o'sadi, right non-'0' da o'sadi lekin s ning ones prefixi bilan
chegaralanadi. left > right bo'lsa — imkonsiz. Oxirida s dagi 1 lar soni
[left, right] ichida bo'lishi kerak.
"""

from typing import List


class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        prefix = [0] * (len(s) + 1)
        for i in range(len(s)):
            prefix[i + 1] = prefix[i] + (1 if s[i] == "1" else 0)
        result = [False] * len(strs)
        for i, t in enumerate(strs):
            left = right = 0
            for j in range(len(t)):
                left += 1 if t[j] == "1" else 0
                right = min(right + (1 if t[j] != "0" else 0), prefix[j + 1])
                if left > right:
                    break
            result[i] = left <= prefix[-1] <= right
        return result
