"""
238. Product of Array Except Self
https://leetcode.com/problems/product-of-array-except-self/

Pattern: Arrays — prefix * suffix without division.
Time: O(n)  Space: O(1) extra (output excluded)
"""

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        out = [1] * n
        left = 1
        for i in range(n):
            out[i] = left
            left *= nums[i]
        right = 1
        for i in range(n - 1, -1, -1):
            out[i] *= right
            right *= nums[i]
        return out
