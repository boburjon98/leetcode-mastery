"""
3909. Compare Sums of Bitonic Parts
https://leetcode.com/problems/compare-sums-of-bitonic-parts/

Pattern: Peak scan + prefix sums
Time: O(n)  Space: O(1) extra
Bitonic array rises then falls. Compare the ascending sum and the
descending sum; the peak belongs to both parts.

EN:
A strictly bitonic array has a unique maximum, so a linear scan finds the
peak index. The ascending part is nums[0..peak] and the descending part
is nums[peak..n - 1]. Sum both slices and compare: return 0 if the left
sum is larger, 1 if the right sum is larger, and -1 if they are equal.
The peak is included twice, once on each side, as the statement requires.
Values reach 1e9 and n reaches 1e5, so the sums use Python integers.

UZ:
Qat'iy bitonik massivda yagona maksimum bor, shuning uchun chiziqli
skaner cho'qqi indeksini topadi. O'suvchi qism nums[0..peak], kamayuvchi
qism nums[peak..n - 1]. Ikkala bo'lak yig'indisini solishtiramiz: chap
katta bo'lsa 0, o'ng katta bo'lsa 1, teng bo'lsa -1. Cho'qqi shartga
ko'ra har ikki tomonda bir marta qo'shiladi. Qiymatlar 1e9 gacha, n
1e5 gacha, yig'indilar Python butun sonlarida hisoblanadi.
"""

from typing import List


class Solution:
    def compareBitonicSums(self, nums: List[int]) -> int:
        peak = 0
        for i in range(1, len(nums)):
            if nums[i] > nums[peak]:
                peak = i
        left = sum(nums[: peak + 1])
        right = sum(nums[peak:])
        if left > right:
            return 0
        if left < right:
            return 1
        return -1
