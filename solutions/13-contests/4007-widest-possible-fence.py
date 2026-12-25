"""
4007. Widest Possible Fence
https://leetcode.com/problems/widest-possible-fence/

Pattern: Frequency table + enumerate height pairs
Time: O(n + m^2)  Space: O(m^2)
n ≤ 1000, m = distinct heights.

EN:
Fence columns must share one height h. Each column is either a raw plank of
height h, two equal planks stacked (2x→h), or two different heights that sum
to h. Those sources use disjoint originals for a fixed h, so we can add their
counts. Accumulate over all reachable h via singles + pair sums; answer is
the max column count.

UZ:
Barcha ustunlar bir xil balandlik h. Ustun — h balandlikdagi taxta, ikkita
teng (2x→h), yoki yig'indisi h bo'lgan ikki xil. Shu manbalar bir-birini
kesmaydi — sanash mumkin. Barcha erishiladigan h bo'yicha yig'ib, eng katta
ustunlar sonini olamiz.
"""

import collections
from typing import List


class Solution:
    def maximumWidth(self, planks: List[int]) -> int:
        cnt1: dict[int, int] = collections.defaultdict(int)
        for x in planks:
            cnt1[x] += 1

        cnt2: dict[int, int] = collections.defaultdict(int, cnt1)
        cnt = list(cnt1.items())
        for i in range(len(cnt)):
            x, c1 = cnt[i]
            cnt2[x + x] += c1 // 2
            for j in range(i):
                y, c2 = cnt[j]
                cnt2[x + y] += min(c1, c2)
        return max(cnt2.values())
