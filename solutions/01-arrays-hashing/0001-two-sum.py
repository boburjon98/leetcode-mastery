"""
1. Two Sum
https://leetcode.com/problems/two-sum/

Pattern: Arrays & Hashing — one-pass value→index map.
Time: O(n)  Space: O(n)
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i
        raise ValueError("no solution")
