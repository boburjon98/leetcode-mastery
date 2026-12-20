"""
3774. Absolute Difference Between Maximum and Minimum K Elements
https://leetcode.com/problems/absolute-difference-between-maximum-and-minimum-k-elements/

Pattern: Sort, then compare the two extreme k-sums
Time: O(n log n)  Space: O(n)
Return the absolute difference between the sum of the k largest
values and the sum of the k smallest values. n ≤ 100.

EN:
Sort the array. The first k values are the smallest and the last k
values are the largest. Subtract the two sums and return the
absolute difference.

UZ:
Massivni tartiblaymiz. Birinchi k ta qiymat eng kichiklari, oxirgi k
ta qiymat eng kattalaridir. Ikki yig'indini ayirib, absolut farqni
qaytaramiz.
"""

from typing import List


class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        nums = sorted(nums)
        return abs(sum(nums[-k:]) - sum(nums[:k]))
