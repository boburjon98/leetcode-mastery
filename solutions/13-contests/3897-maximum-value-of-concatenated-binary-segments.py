"""
3897. Maximum Value of Concatenated Binary Segments
https://leetcode.com/problems/maximum-value-of-concatenated-binary-segments/

Pattern: Greedy segment order + modular bit accumulate
Time: O(n log n)  Space: O(n)
Each segment is 1^a 0^b; reorder to maximize the binary integer.

EN:
    Sort segments so denser leading-1 blocks come first (all-1s earliest,
    all-0s last; mixed by density (1−2^{−a})/(1−2^{−(a+b)})). Concatenate
    left→right mod 10⁹+7: shift ans by 2^{a+b}, then add the ones-block
    value (2^a−1)·2^b.

UZ:
Segmentlarni oldinga qalinroq 1-bloklar keladigan qilib sortlaymiz (faqat
1 lar eng oldinda, faqat 0 lar oxirida; aralashlar zichlik bo'yicha).
Chap→o'ng 10⁹+7 da: ans ni 2^{a+b} ga siljitamiz, so'ng (2^a−1)·2^b ni
qo'shamiz.
"""

import math
from typing import List


class Solution:
    def maxValue(self, nums1: List[int], nums0: List[int]) -> int:
        MOD = 10**9 + 7

        def key(a: int, b: int):
            if a == 0:
                return (0, 0.0, 0, 0)
            if b == 0:
                return (3, 0.0, 0, 0)
            L = a + b
            if a >= 45:
                return (2, 1.0, a, -b)
            fa = math.ldexp(1.0, -a)
            fL = math.ldexp(1.0, -L)
            return (2, (1.0 - fa) / (1.0 - fL), a, -b)

        segs = sorted(zip(nums1, nums0), key=lambda ab: key(*ab), reverse=True)
        ans = 0
        for a, b in segs:
            L = a + b
            ans = ans * pow(2, L, MOD) % MOD
            if a:
                ones = (pow(2, a, MOD) - 1) * pow(2, b, MOD) % MOD
                ans = (ans + ones) % MOD
        return ans
