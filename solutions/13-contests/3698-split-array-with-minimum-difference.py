"""
3698. Split Array With Minimum Difference
https://leetcode.com/problems/split-array-with-minimum-difference/

Pattern: Prefix sums plus increasing and decreasing flags
Time: O(n)  Space: O(n)
Split into a strictly increasing left part and a strictly
decreasing right part. Minimize the absolute sum difference,
or return -1. n ≤ 1e5.

EN:
A split after index i is valid only when the prefix through i
is strictly increasing and the suffix from i+1 is strictly
decreasing. Mark every prefix that stays strictly increasing
and every suffix that stays strictly decreasing. Then test each
split, using prefix sums for the two part sums, and keep the
smallest absolute difference. If no split is valid, return -1.

UZ:
i indeksidan keyingi bo'linish faqat i gacha bo'lgan prefiks
qat'iy o'suvchi va i+1 dan boshlanadigan suffiks qat'iy
kamayuvchi bo'lganda yaroqli. Qat'iy o'suvchi qoladigan har bir
prefiksni va qat'iy kamayuvchi qoladigan har bir suffiksni
belgilaymiz. Keyin har bir bo'linishni sinaymiz, ikki qism
yig'indisi uchun prefiks yig'indilaridan foydalanamiz va eng
kichik absolut farqni saqlaymiz. Yaroqli bo'linish bo'lmasa -1
qaytaramiz.
"""

from typing import List


class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)
        inc = [False] * n
        inc[0] = True
        for i in range(1, n):
            inc[i] = inc[i - 1] and nums[i] > nums[i - 1]
        dec = [False] * n
        dec[n - 1] = True
        for i in range(n - 2, -1, -1):
            dec[i] = dec[i + 1] and nums[i] > nums[i + 1]
        pref = [0] * (n + 1)
        for i, v in enumerate(nums):
            pref[i + 1] = pref[i] + v
        best = -1
        for i in range(n - 1):
            if inc[i] and dec[i + 1]:
                diff = abs(pref[i + 1] - (pref[n] - pref[i + 1]))
                if best == -1 or diff < best:
                    best = diff
        return best
