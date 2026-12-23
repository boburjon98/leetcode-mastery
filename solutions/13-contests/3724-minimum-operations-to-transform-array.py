"""
3724. Minimum Operations to Transform Array
https://leetcode.com/problems/minimum-operations-to-transform-array/

Pattern: Match the prefix, then append from the best index
Time: O(n)  Space: O(1)
Turn nums1 into nums2 by incrementing or decrementing an
element, or by appending a copy of an element. nums2 is
one element longer than nums1. n ≤ 1e5.

EN:
The first n positions of nums2 must be reached from the
matching positions of nums1, and each position costs the
absolute difference. The last value of nums2 must come
from one append. The copied value can be any number on
the path that changes nums1[i] into nums2[i], because
those steps are already paid. The cheapest append
therefore uses the index whose closed interval between
nums1[i] and nums2[i] is closest to nums2[n]. Add that
distance and the one append operation to the prefix cost.

UZ:
nums2 ning birinchi n ta pozitsiyasi nums1 ning mos
pozitsiyalaridan olinishi kerak va har bir pozitsiya
absolut farqqa teng turadi. nums2 ning oxirgi qiymati
bitta qo'shishdan kelishi kerak. Nusxa olinadigan qiymat
nums1[i] ni nums2[i] ga o'zgartirish yo'lidagi istalgan
son bo'lishi mumkin, chunki bu qadamlar allaqachon
to'langan. Eng arzon qo'shish shuning uchun nums1[i] va
nums2[i] orasidagi yopiq oraliq nums2[n] ga eng yaqin
bo'lgan indeksdan foydalanadi. Shu masofa va bitta
qo'shish amalini prefiks narxiga qo'shamiz.
"""

from typing import List


class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        base = 0
        for i in range(n):
            base += abs(nums1[i] - nums2[i])
        target = nums2[n]
        extra = None
        for i in range(n):
            lo = min(nums1[i], nums2[i])
            hi = max(nums1[i], nums2[i])
            if lo <= target <= hi:
                dist = 0
            else:
                dist = min(abs(target - lo), abs(target - hi))
            extra = dist if extra is None else min(extra, dist)
        return base + extra + 1
