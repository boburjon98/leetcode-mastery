"""
41. First Missing Positive
https://leetcode.com/problems/first-missing-positive/

Pattern: Arrays — cyclic placement / index as hash
Time: O(n)  Space: O(1)

EN:
The answer is in 1..n+1. Swap each value v in [1,n] into slot v-1 until fixed
or out of range. Then the first index i with nums[i] != i+1 is the missing
positive; if all match, answer is n+1.

UZ:
Javob 1..n+1 oralig'ida. [1,n] dagi har bir v ni v-1 joyiga almashtiramiz —
to'g'ri joyga tushguncha yoki diapazondan chiqguncha. Keyin nums[i] != i+1
bo'lgan birinchi i — yetishmayotgan musbat; hammasi mos kelsa javob n+1.
"""

from typing import List


class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1
