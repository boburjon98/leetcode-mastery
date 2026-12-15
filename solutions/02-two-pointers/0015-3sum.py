"""
15. 3Sum
https://leetcode.com/problems/3sum/

Pattern: Two Pointers on sorted array + skip duplicates.
Time: O(n^2)  Space: O(1) extra (excluding output)
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans: list[list[int]] = []
        for i in range(n):
            if i and nums[i] == nums[i - 1]:
                continue
            if nums[i] > 0:
                break
            lo, hi = i + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if total == 0:
                    ans.append([nums[i], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
                elif total < 0:
                    lo += 1
                else:
                    hi -= 1
        return ans
