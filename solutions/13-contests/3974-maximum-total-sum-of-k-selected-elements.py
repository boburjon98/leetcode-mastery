"""
3974. Maximum Total Sum of K Selected Elements
https://leetcode.com/problems/maximum-total-sum-of-k-selected-elements/

Pattern: Greedy sort + multiplier weights
Time: O(n log n)  Space: O(k)
Pick k nums; each step take x or x·mul, then mul−− (floor weight at 1).

EN:
    Effective weights are max(1, mul−i) for the i-th processed pick. Pair the
    k largest nums with the k largest weights (both sorted descending).

UZ:
Samara vaznlar max(1, mul−i). Eng katta k ta nums ni eng katta vaznlar bilan
juftlaymiz (ikkala ham kamayish bo'yicha).
"""

from typing import List


class Solution:
    def maxSum(self, nums: List[int], k: int, mul: int) -> int:
        weights = [max(1, mul - i) for i in range(k)]
        weights.sort(reverse=True)
        nums = sorted(nums, reverse=True)
        return sum(nums[i] * weights[i] for i in range(k))
