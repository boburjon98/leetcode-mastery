"""
3818. Minimum Prefix Removal to Make Array Strictly Increasing
https://leetcode.com/problems/minimum-prefix-removal-to-make-array-strictly-increasing/

Pattern: Longest strictly increasing suffix
Time: O(n)  Space: O(1)
Remove the shortest prefix so the remaining suffix is
strictly increasing. Return that prefix length. A single
remaining element is already strictly increasing. n ≤ 1e5.

EN:
The remaining array must be a suffix, so the shortest
removed prefix is whatever sits before the longest
strictly increasing suffix. Start at the last index and
walk left while the previous value is strictly smaller
than the current one. The first index that breaks that
order is the start of the longest valid suffix, and that
index is also the length of the prefix that must be
removed. If the walk reaches the front, the whole array
already works and the removed prefix is empty.

UZ:
Qolgan massiv suffiks bo'lishi kerak, shuning uchun eng
qisqa olib tashlanadigan prefiks eng uzun qat'iy o'suvchi
suffiksdan oldin turgan qismdir. Oxirgi indeksdan
boshlaymiz va oldingi qiymat joriydan qat'iy kichik
bo'lganda chapga yuramiz. Shu tartibni buzgan birinchi
indeks eng uzun yaroqli suffiksning boshi, va shu indeks
olib tashlanishi kerak bo'lgan prefiks uzunligidir. Yurish
boshiga yetsa, butun massiv allaqachon yaroqli va
olib tashlangan prefiks bo'sh.
"""

from typing import List


class Solution:
    def minimumPrefixLength(self, nums: List[int]) -> int:
        n = len(nums)
        i = n - 1
        while i > 0 and nums[i - 1] < nums[i]:
            i -= 1
        return i
