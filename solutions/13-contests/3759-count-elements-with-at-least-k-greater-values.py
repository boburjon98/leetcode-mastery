"""
3759. Count Elements With at Least K Greater Values
https://leetcode.com/problems/count-elements-with-at-least-k-greater-values/

Pattern: Sort and count strictly greater values by equal groups
Time: O(n log n)  Space: O(n)
Count how many elements have at least k strictly greater values
in the array. n ≤ 1e5, 0 ≤ k < n.

EN:
If k is 0, every element qualifies. Otherwise sort the array and
scan groups of equal values. For a group that ends at index j,
the number of strictly greater values is n - j. If that count
is at least k, every copy in the group qualifies.

UZ:
k nol bo'lsa, har bir element mos keladi. Aks holda massivni
saralab, teng qiymatlar guruhlarini ko'rib chiqamiz. j indeksida
tugaydigan guruh uchun qat'iy katta qiymatlar soni n - j.
Bu son kamida k bo'lsa, guruhdagi har bir nusxa mos keladi.
"""

from typing import List


class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        if k == 0:
            return len(nums)
        nums = sorted(nums)
        n = len(nums)
        ans = 0
        i = 0
        while i < n:
            j = i
            while j < n and nums[j] == nums[i]:
                j += 1
            greater = n - j
            if greater >= k:
                ans += j - i
            i = j
        return ans
