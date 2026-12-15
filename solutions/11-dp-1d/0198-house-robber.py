"""
198. House Robber
https://leetcode.com/problems/house-robber/

Pattern: 1D DP — rob / skip choice.
Time: O(n)  Space: O(1)
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = prev1 = 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1
