"""
4057. Number of Intersecting Interval Pairs II
https://leetcode.com/problems/number-of-intersecting-interval-pairs-ii/

Pattern: Sort + Fenwick (disjoint count)
Time: O(n log n)  Space: O(n)
Intersecting pairs = C(n,2) − pairs with end < other start. n ≤ 1e5.

EN:
    Sort intervals by start. Sweep left→right: BIT stores ends of seen
    intervals; ends strictly before current start are disjoint. Subtract
    that count from n(n−1)/2.

UZ:
Intervallarni start bo'yicha saralaymiz. Chapdan o'ngga: BIT ko'rilgan
uchlarni saqlaydi; joriy start dan kichik uchlar disjoint. Shu sonni
n(n−1)/2 dan ayiramiz.
"""

import bisect
from typing import List


class Solution:
    def countIntersectingIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        intervals = sorted(intervals)
        ends = sorted(b for _, b in intervals)
        mp = {v: i + 1 for i, v in enumerate(ends)}
        m = len(ends)
        bit = [0] * (m + 1)

        def add(i: int) -> None:
            while i <= m:
                bit[i] += 1
                i += i & -i

        def sum_prefix(i: int) -> int:
            s = 0
            while i:
                s += bit[i]
                i -= i & -i
            return s

        non = 0
        for a, b in intervals:
            idx = bisect.bisect_left(ends, a)
            non += sum_prefix(idx)
            add(mp[b])

        return n * (n - 1) // 2 - non
