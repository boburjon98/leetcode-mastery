"""
11. Container With Most Water
https://leetcode.com/problems/container-with-most-water/

Pattern: Two Pointers — move the shorter wall inward.
Time: O(n)  Space: O(1)
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        lo, hi = 0, len(height) - 1
        best = 0
        while lo < hi:
            h = min(height[lo], height[hi])
            best = max(best, h * (hi - lo))
            if height[lo] <= height[hi]:
                lo += 1
            else:
                hi -= 1
        return best
