"""
3674. Minimum Operations to Equalize Array
https://leetcode.com/problems/minimum-operations-to-equalize-array/

Pattern: Already equal, or one whole-array AND
Time: O(n)  Space: O(1)
One operation replaces a subarray by the bitwise AND of its
elements. Return the minimum operations needed to make every
element equal. n ≤ 100.

EN:
If every value already equals the first value, no operation is
needed. Otherwise one operation on the whole array replaces every
element by the AND of all values, so the array becomes equal.

UZ:
Har bir qiymat allaqachon birinchi qiymatga teng bo'lsa, amal kerak
emas. Aks holda butun massivga bitta amal har bir elementni barcha
qiymatlarning AND iga almashtiradi, shuning uchun massiv teng
bo'ladi.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        first = nums[0]
        for x in nums:
            if x != first:
                return 1
        return 0
