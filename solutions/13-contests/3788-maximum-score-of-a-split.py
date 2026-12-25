"""
3788. Maximum Score of a Split
https://leetcode.com/problems/maximum-score-of-a-split/

Pattern: Prefix sums and suffix minima
Time: O(n)  Space: O(n)
Split after index i and score prefixSum(i) - suffixMin(i).
Return the maximum score. n ≤ 1e5.

EN:
Build the minimum of every suffix. Then scan split positions
from left to right while keeping the prefix sum. At each split,
subtract the minimum of the remaining suffix from that prefix
sum, and keep the largest score.

UZ:
Har bir suffiks minimumini quramiz. Keyin prefiks yig'indisini
saqlab, bo'linish pozitsiyalarini chapdan o'ngga yuramiz. Har
bir bo'linishda qolgan suffiks minimumini shu prefiks
yig'indisidan ayiramiz va eng katta ballni saqlaymiz.
"""


class Solution:
    def maximumScore(self, nums: list[int]) -> int:
        n = len(nums)
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = nums[i] if nums[i] < suffix_min[i + 1] else suffix_min[i + 1]
        prefix = 0
        best = None
        for i in range(n - 1):
            prefix += nums[i]
            score = prefix - suffix_min[i + 1]
            if best is None or score > best:
                best = score
        return best
