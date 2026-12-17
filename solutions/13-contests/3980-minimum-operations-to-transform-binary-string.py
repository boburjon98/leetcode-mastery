"""
3980. Minimum Operations to Transform Binary String
https://leetcode.com/problems/minimum-operations-to-transform-binary-string/

Pattern: Greedy left-to-right (0→1 and 11→00)
Time: O(n)  Space: O(n)
Ops: flip a lone 0→1, or flip adjacent 11→00.

EN:
    Walk i left→right. Matching bit → skip. Need a 1 under a 0 → flip 0→1.
    Need a 0 under a 1 → ensure next is 1 (flip if needed), then 11→00 and
    advance. On the last bit alone, borrow the previous pair (or −1 if i=0).

UZ:
Chap→o'ng yuramiz. Mos bit → o'tkazamiz. 0 ostida 1 kerak → 0→1. 1 ostida
0 kerak → keyingisini 1 qilib, 11→00 va oldinga. Oxirgi bit yolg'iz bo'lsa
oldingi juftlikdan foydalanamiz (i=0 bo'lsa −1).
"""


class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        n = len(s1)
        s = list(s1)
        ops = 0
        i = 0
        guard = 0
        while i < n:
            guard += 1
            if guard > 5 * n:
                return -1
            if s[i] == s2[i]:
                i += 1
                continue
            if s[i] == "0":
                s[i] = "1"
                ops += 1
                continue
            if i + 1 < n:
                if s[i + 1] == "0":
                    s[i + 1] = "1"
                    ops += 1
                s[i] = "0"
                s[i + 1] = "0"
                ops += 1
                i += 1
            else:
                if i == 0:
                    return -1
                if s[i - 1] == "0":
                    s[i - 1] = "1"
                    ops += 1
                s[i - 1] = "0"
                s[i] = "0"
                ops += 1
                i -= 1
        return ops
