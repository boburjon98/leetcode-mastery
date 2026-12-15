"""
78. Subsets
https://leetcode.com/problems/subsets/

Pattern: Backtracking — include / skip each index.
Time: O(n * 2^n)  Space: O(n) recursion (+ output)
"""

from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans: list[list[int]] = []
        path: list[int] = []

        def dfs(i: int) -> None:
            if i == len(nums):
                ans.append(path.copy())
                return
            path.append(nums[i])
            dfs(i + 1)
            path.pop()
            dfs(i + 1)

        dfs(0)
        return ans
