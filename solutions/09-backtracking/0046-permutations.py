"""
46. Permutations
https://leetcode.com/problems/permutations/

Pattern: Backtracking — used-mask / swap style path building.
Time: O(n * n!)  Space: O(n)
"""

from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans: list[list[int]] = []
        path: list[int] = []
        used = [False] * len(nums)

        def dfs() -> None:
            if len(path) == len(nums):
                ans.append(path.copy())
                return
            for i, x in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(x)
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return ans
