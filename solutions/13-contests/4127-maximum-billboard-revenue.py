"""
4127. Maximum Billboard Revenue
https://leetcode.com/problems/maximum-billboard-revenue/

Pattern: 1D DP + binary search
Time: O(n log n)  Space: O(n)

EN:
Build prefix/suffix best revenue for normal billboards spaced by gap.
Then try each city as the single digital billboard (needs 2*gap clearance)
and add best left + boost*rev + best right. Also keep the no-digital case.

UZ:
Oddiy billboardlar uchun gap masofali prefix/suffix eng yaxshi daromadni
hisoblaymiz. Keyin har bir shaharni yagona digital deb sinab ko'ramiz
(2*gap bo'shliq kerak): chap + boost*rev + o'ng. Digital yo'q holatni ham
saqlaymiz.
"""

from bisect import bisect_left
from typing import List


class Solution:
    def maxRevenue(
        self, positions: List[int], revenue: List[int], gap: int, boost: int
    ) -> int:
        n = len(positions)
        left = [0] * (n + 1)
        right = [0] * (n + 1)

        for i, pos in enumerate(positions):
            k = bisect_left(positions, pos - gap + 1)
            left[i + 1] = max(left[i], left[k] + revenue[i])

        for i in range(n - 1, -1, -1):
            k = bisect_left(positions, positions[i] + gap)
            right[i] = max(right[i + 1], revenue[i] + right[k])

        ans = left[n]
        for i, pos in enumerate(positions):
            l = bisect_left(positions, pos - 2 * gap + 1)
            r = bisect_left(positions, pos + 2 * gap)
            ans = max(ans, left[l] + boost * revenue[i] + right[r])
        return ans
