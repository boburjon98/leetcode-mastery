"""
4093. Maximize Sum After At Most K Digit Rearrangements
https://leetcode.com/problems/maximize-sum-after-at-most-k-digit-rearrangements/

Pattern: Greedy top-k digit-sort gains
Time: O(n log n)  Space: O(n)
At most k numbers: rearrange digits descending; maximize array sum.

EN:
    For each x, gain = max_digit_perm(x) − x ≥ 0. Sort gains descending and
    add the top k to sum(nums). Rearrangements are independent.

UZ:
Har x uchun gain = max_digit_perm(x) − x ≥ 0. Gainlarni kamayish bo'yicha
saralab, eng katta k tasini sum(nums) ga qo'shamiz. Amallar mustaqil.
"""

from typing import List


class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        total = sum(nums)
        gains = []
        for x in nums:
            mx = int("".join(sorted(str(x), reverse=True)))
            gains.append(mx - x)
        gains.sort(reverse=True)
        return total + sum(gains[:k])
