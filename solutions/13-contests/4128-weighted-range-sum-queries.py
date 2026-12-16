"""
4128. Weighted Range Sum Queries
https://leetcode.com/problems/weighted-range-sum-queries/

Pattern: Fenwick / BIT (two trees)
Time: O((n + q) log n)  Space: O(n)

EN:
Weighted sum on [l,r] is sum (i-l+1)*nums[i] = S1 - (l-1)*S0,
where S0 = sum nums, S1 = sum i*nums[i]. Maintain both with Fenwick trees;
point updates adjust by the delta.

UZ:
[l,r] dagi vaznli yig'indi sum (i-l+1)*nums[i] = S1 - (l-1)*S0,
bu yerda S0 = sum nums, S1 = sum i*nums[i]. Ikkalasini Fenwick bilan
saqlaymiz; nuqta yangilash delta bo'yicha tuzatiladi.
"""

from typing import List


class Solution:
    def rangeWeightedSum(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        t0 = [0] * (n + 1)
        t1 = [0] * (n + 1)

        def add(i: int, d0: int, d1: int) -> None:
            i += 1
            while i <= n:
                t0[i] += d0
                t1[i] += d1
                i += i & -i

        def pref(i: int) -> tuple[int, int]:
            a = b = 0
            while i > 0:
                a += t0[i]
                b += t1[i]
                i -= i & -i
            return a, b

        for i, v in enumerate(nums):
            add(i, v, i * v)

        res: List[int] = []
        for q in queries:
            if q[0] == 1:
                i, v = q[1], q[2]
                d = v - nums[i]
                nums[i] = v
                add(i, d, i * d)
            else:
                l, r = q[1], q[2]
                a1, b1 = pref(r + 1)
                a0, b0 = pref(l)
                s0 = a1 - a0
                s1 = b1 - b0
                res.append(s1 - (l - 1) * s0)
        return res
