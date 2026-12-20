"""
3828. Final Element After Subarray Deletions
https://leetcode.com/problems/final-element-after-subarray-deletions/

Pattern: The larger endpoint survives optimal play
Time: O(1)  Space: O(1)
Players alternately delete a proper subarray until one element
remains. Alice maximizes that element and Bob minimizes it. Return
the final element under optimal play. n ≤ 1e5.

EN:
If the array has one element, that element is the answer. Otherwise
the first and last elements are the only candidates that can still
be the survivor after both players act optimally. Alice can force
the larger of those two endpoints, and Bob cannot force a smaller
value, so the answer is the maximum of the two endpoints.

UZ:
Massivda bitta element bo'lsa, javob shu elementdir. Aks holda
birinchi va oxirgi elementlar ikkala o'yinchi optimal o'ynagandan
keyin ham qolishi mumkin bo'lgan yagona nomzodlardir. Alisa shu ikki
chetdan kattasini majburlay oladi, Bob esa kichikroq qiymatni
majburlay olmaydi, shuning uchun javob ikki chetning maksimumidir.
"""

from typing import List


class Solution:
    def finalElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return nums[0] if nums[0] > nums[-1] else nums[-1]
