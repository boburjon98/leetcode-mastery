"""
3971. Maximum Total Value
https://leetcode.com/problems/maximum-total-value/

Pattern: Binary search on threshold + arithmetic-series sum
Time: O(n log V)  Space: O(1)
V = max(value); answer mod 1e9+7.

EN:
    Each item i can be picked repeatedly: first take value[i], then value[i]-decay[i],
    … while positive. Prefer larger contributions. Binary-search the smallest
    threshold x such that the number of picks that yield ≥ x is ≤ m. Sum those
    arithmetic progressions with the closed form; if m still has leftover picks,
    fill them with (x-1). If even all picks ≥ 1 fit in m, just take everything ≥ 1.

UZ:
Har element i ni takroran olish mumkin: value[i], value[i]-decay[i], … musbat
bo'lguncha. Katta hissalarni afzal ko'ramiz. ≥ x beradigan olishlar soni ≤ m
bo'ladigan eng kichik x ni binary search qilamiz. Shu arifmetik progressiyalar
yig'indisini formulada hisoblaymiz; m da joy qolsa (x-1) bilan to'ldiramiz.
Agar ≥ 1 bo'lgan barcha olishlar m ga sig'sa — ularning yig'indisini qaytaramiz.
"""

from typing import List


class Solution:
    def maxTotalValue(self, value: List[int], decay: List[int], m: int) -> int:
        MOD = 10**9 + 7

        def binary_search(left, right, check):
            while left <= right:
                mid = left + (right - left) // 2
                if check(mid):
                    right = mid - 1
                else:
                    left = mid + 1
            return left

        def total(x):
            result = cnt = 0
            for i in range(len(value)):
                if value[i] - x < 0:
                    continue
                t = (value[i] - x) // decay[i] + 1
                if t % 2 == 0:
                    result = (
                        result
                        + (value[i] + (value[i] - decay[i] * (t - 1))) * (t // 2)
                    ) % MOD
                else:
                    result = (
                        result + (value[i] - decay[i] * ((t - 1) // 2)) * t
                    ) % MOD
                cnt += t
            return result, cnt

        def check(x):
            return total(x)[1] <= m

        if check(1):
            return total(1)[0]
        x = binary_search(2, max(value), check)
        result, cnt = total(x)
        result = (result + (m - cnt) * (x - 1)) % MOD
        return result
