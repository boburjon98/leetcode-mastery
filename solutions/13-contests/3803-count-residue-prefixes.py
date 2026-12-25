"""
3803. Count Residue Prefixes
https://leetcode.com/problems/count-residue-prefixes/

Pattern: Running distinct set
Time: O(n)  Space: O(1) alphabet
Count prefixes where #distinct == len % 3.

EN:
    Grow a set of seen letters left→right. After each index i, if
    |seen| == (i+1) % 3, count a residue prefix.

UZ:
Chapdan o'ngga ko'rilgan harflar to'plamini oshiramiz. Har i dan keyin
|seen| == (i+1) % 3 bo'lsa residue prefix sanaymiz.
"""


class Solution:
    def residuePrefixes(self, s: str) -> int:
        seen: set[str] = set()
        ans = 0
        for i, ch in enumerate(s):
            seen.add(ch)
            if len(seen) == (i + 1) % 3:
                ans += 1
        return ans
