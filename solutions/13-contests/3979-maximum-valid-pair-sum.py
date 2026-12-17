"""
3979. Maximum Valid Pair Sum
https://leetcode.com/problems/maximum-valid-pair-sum/

Pattern: Running prefix max with gap k
Time: O(n)  Space: O(1)
Max nums[i]+nums[j] over pairs with j−i ≥ k.

EN:
    For right end j ≥ k, best left is max on [0, j−k]. Grow that max by
    folding in nums[j−k] as j advances; track max of mx + nums[j].

UZ:
O'ng uch j ≥ k uchun eng yaxshi chap — [0, j−k] dagi max. j oshganda
nums[j−k] ni mx ga qo'shamiz; mx + nums[j] maksimumini saqlaymiz.
"""

from typing import List


class Solution:
    def maxValidPairSum(self, nums: List[int], k: int) -> int:
        mx = float("-inf")
        ans = float("-inf")
        for j in range(k, len(nums)):
            mx = max(mx, nums[j - k])
            ans = max(ans, mx + nums[j])
        return int(ans)
