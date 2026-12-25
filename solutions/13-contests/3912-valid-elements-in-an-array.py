"""
3912. Valid Elements in an Array
https://leetcode.com/problems/valid-elements-in-an-array/

Pattern: Prefix / suffix maxima
Time: O(n)  Space: O(n)

EN:
    nums[i] is valid if it is a strict left-max or strict right-max (ends always
    count). Precompute left_max / right_max, then keep i when nums[i] beats the
    max strictly to its left or strictly to its right.

UZ:
nums[i] yaroqli, agar qat'iy chap-maks yoki o'ng-maks bo'lsa (uchlar doim).
left_max / right_max ni oldindan hisoblab, nums[i] chap yoki o'ngdagi
maksimumdan katta bo'lsa olamiz.
"""

from typing import List


class Solution:
    def findValidElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n == 1:
            return nums[:]

        left_max = [0] * n
        right_max = [0] * n

        left_max[0] = nums[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], nums[i])

        right_max[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], nums[i])

        ans = [nums[0]]
        for i in range(1, n - 1):
            if nums[i] > left_max[i - 1] or nums[i] > right_max[i + 1]:
                ans.append(nums[i])

        ans.append(nums[n - 1])
        return ans
