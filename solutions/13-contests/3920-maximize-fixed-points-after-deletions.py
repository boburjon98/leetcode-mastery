"""
3920. Maximize Fixed Points After Deletions
https://leetcode.com/problems/maximize-fixed-points-after-deletions/

Pattern: Sort by deletions-needed + LIS (patience)
Time: O(n log n)  Space: O(n)

EN:
    After deletions, indices shift left. Value x at original index i becomes a
    fixed point iff we delete exactly i−x elements before it (so i≥x). Among
    such candidates, deletions-needed (i−x) must be non-decreasing along the
    chosen set, and the values x must be strictly increasing (distinct final
    indices). Sort by (i−x, x) and take LIS length of the x sequence.

UZ:
O'chirishlardan keyin indekslar chapga siljiydi. Asl indeks i dagi x qiymati
faqat oldidan i−x ta element o'chirilganda fixed point bo'ladi (i≥x). Tanlangan
to'plamda (i−x) o'suvchi (tenglik mumkin), x esa qat'iy o'suvchi bo'lishi
kerak. (i−x, x) bo'yicha sortlab, x larning LIS uzunligini olamiz.
"""

import bisect
from typing import List


class Solution:
    def maxFixedPoints(self, nums: List[int]) -> int:
        def longest_increasing_subsequence(arr):
            result = []
            for x in arr:
                i = bisect.bisect_left(result, x)
                if i == len(result):
                    result.append(x)
                else:
                    result[i] = x
            return len(result)

        return longest_increasing_subsequence(
            [
                x
                for _, x in sorted(
                    (i - x, x) for i, x in enumerate(nums) if i - x >= 0
                )
            ]
        )
