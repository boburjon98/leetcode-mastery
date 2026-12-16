"""
4074. Maximum Product Pair With Target Sum
https://leetcode.com/problems/maximum-product-pair-with-target-sum/

Pattern: Brute pair scan (n ≤ 100) / hash complement
Time: O(n^2)  Space: O(1)
(Hash map of last index per value is O(n) / O(n).)

EN:
Find distinct indices (i, j) with nums[i] + nums[j] == target and
nums[i] > nums[j], maximizing the product. n is tiny, so check every ordered
pair; keep the best product (or [-1, -1]). Equal values that sum to target are
invalid because neither side is strictly larger.

UZ:
nums[i]+nums[j]==target va nums[i]>nums[j] bo'lgan (i,j) juftliklar ichida
ko'paytma eng katta bo'lsin. n kichik — barcha juftliklarni tekshiramiz; eng
yaxshi ko'paytmani saqlaymiz (yoki [-1,-1]). Teng qiymatlar yaroqsiz, chunki
hech biri qat'iy katta emas.
"""

from typing import List, Optional


class Solution:
    def maxProductPair(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        best: Optional[List[int]] = None
        best_prod: Optional[int] = None
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if nums[i] + nums[j] == target and nums[i] > nums[j]:
                    prod = nums[i] * nums[j]
                    if best_prod is None or prod > best_prod:
                        best_prod = prod
                        best = [i, j]
        return best if best is not None else [-1, -1]
