"""
217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/

Pattern: Arrays & Hashing — set membership.
Time: O(n)  Space: O(n)
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
