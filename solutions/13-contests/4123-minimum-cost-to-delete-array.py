"""
4123. Minimum Cost to Delete Array
https://leetcode.com/problems/minimum-cost-to-delete-array/

Pattern: Greedy / parity selection
Time: O(n log n)  Space: O(n)

EN:
Each delete charges the two endpoints of a length>=2 subarray.
nums[0] and nums[-1] must be charged. Among the middle, we must pick an even
count of values (including zero). To minimize the sum, sort the middle and
greedily take consecutive pairs while their sum is negative.

UZ:
Har o'chirish uzunligi >=2 bo'lgan subarray uchlarini hisoblaydi.
nums[0] va nums[-1] majburiy. O'rtadagilardan juft son tanlaymiz (0 ham mumkin).
Yig'indini kamaytirish uchun o'rtani sortlab, juft juft qo'shamiz — yig'indi
manfiy bo'lguncha.
"""

from typing import List


class Solution:
    def minCost(self, nums: List[int]) -> int:
        ans = nums[0] + nums[-1]
        mid = sorted(nums[1:-1])
        for i in range(0, len(mid) - 1, 2):
            s = mid[i] + mid[i + 1]
            if s >= 0:
                break
            ans += s
        return ans
