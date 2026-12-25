"""
4142. Smallest Balanced Split Queries
https://leetcode.com/problems/smallest-balanced-split-queries/

Pattern: Prefix/suffix distinct counts + memoize queries
Time: O(n * m + q)  Space: O(m)  m = C(26,2)+26 = 351 distinct ranges

EN:
At most 351 distinct letter ranges. For each range [L,R], build prefix and
suffix counts of distinct letters inside the range, then scan split i for
prefix[i]==suffix[i+1]. Cache per (L,R).

UZ:
Ko'pi bilan 351 ta turli harf diapazoni. Har [L,R] uchun diapazondagi
turli harflarning prefix/suffix sonini quramiz, keyin i bo'yicha
prefix[i]==suffix[i+1] ni qidiramiz. (L,R) bo'yicha keshlaymiz.
"""

from typing import List


class Solution:
    def balancedSplits(self, s: str, queries: List[str]) -> List[int]:
        n = len(s)
        codes = [ord(c) - 97 for c in s]
        memo = [[-2] * 26 for _ in range(26)]

        def solve(lo: int, hi: int) -> int:
            pref = [0] * (n + 1)
            seen = [False] * 26
            cur = 0
            for i, c in enumerate(codes):
                if lo <= c <= hi and not seen[c]:
                    seen[c] = True
                    cur += 1
                pref[i + 1] = cur

            suf = [0] * (n + 2)
            seen = [False] * 26
            cur = 0
            for i in range(n - 1, -1, -1):
                c = codes[i]
                if lo <= c <= hi and not seen[c]:
                    seen[c] = True
                    cur += 1
                suf[i] = cur

            for i in range(n - 1):
                if pref[i + 1] == suf[i + 1]:
                    return i
            return -1

        ans: List[int] = []
        for q in queries:
            lo, hi = ord(q[0]) - 97, ord(q[1]) - 97
            if memo[lo][hi] == -2:
                memo[lo][hi] = solve(lo, hi)
            ans.append(memo[lo][hi])
        return ans
