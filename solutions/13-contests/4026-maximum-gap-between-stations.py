"""
4026. Maximum Gap Between Stations
https://leetcode.com/problems/maximum-gap-between-stations/

Pattern: Leftmost / rightmost subsequence bounds
Time: O(n log m)  Space: O(m)
Max consecutive station-index gap over increasing skill matches.

EN:
    For each skill char, list station indices. L[i] = leftmost feasible
    match after L[i−1]; R[i] = rightmost before R[i+1]. Max gap is
    max(R[i+1] − L[i]). n=1 → 0.

UZ:
Har skill harfi uchun station indekslari. L[i] — L[i−1] dan keyingi eng
chap match; R[i] — R[i+1] dan oldingi eng o'ng. Max gap = max(R[i+1]−L[i]).
n=1 → 0.
"""

import bisect
from collections import defaultdict


class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n = len(skill)
        if n == 1:
            return 0

        pos: dict[str, list[int]] = defaultdict(list)
        for i, c in enumerate(station):
            pos[c].append(i)

        opts = [pos[c] for c in skill]

        L = [0] * n
        cur = -1
        for i in range(n):
            j = bisect.bisect_right(opts[i], cur)
            L[i] = opts[i][j]
            cur = L[i]

        R = [0] * n
        cur = len(station)
        for i in range(n - 1, -1, -1):
            j = bisect.bisect_left(opts[i], cur) - 1
            R[i] = opts[i][j]
            cur = R[i]

        ans = 0
        for i in range(n - 1):
            gap = R[i + 1] - L[i]
            if gap > ans:
                ans = gap
        return ans
