"""
3745. Maximize Expression of Three Elements
https://leetcode.com/problems/maximize-expression-of-three-elements/

Pattern: Sort and pick extremes
Time: O(n log n)  Space: O(n)
Maximize a + b - c using three distinct indices. n ≤ 100.

EN:
To maximize a + b - c, a and b should be the two largest values and c
should be the smallest value. Sort the array and return the sum of the
last two elements minus the first element.

UZ:
a + b - c ni maksimallashtirish uchun a va b eng katta ikki qiymat,
c esa eng kichik qiymat bo'lishi kerak. Massivni saralab, oxirgi ikki
element yig'indisidan birinchi elementni ayiramiz.
"""


class Solution:
    def maximizeExpressionOfThree(self, nums: list[int]) -> int:
        nums = sorted(nums)
        return nums[-1] + nums[-2] - nums[0]
