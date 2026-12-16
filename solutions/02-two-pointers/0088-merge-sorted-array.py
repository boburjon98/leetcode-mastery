"""
88. Merge Sorted Array
https://leetcode.com/problems/merge-sorted-array/

Pattern: Two Pointers — fill from the back
Time: O(m + n)  Space: O(1)

EN:
nums1 already has spare room at the end, so merge backwards: compare the last
live value of each array and drop the larger one into the free slot. That way
we never overwrite something we still need. Keep going until nums2 is empty;
whatever is left in nums1 is already in place.

UZ:
nums1 oxirida bo'sh joy bor, shuning uchun orqadan birlashtiramiz: har bir
massivning oxirgi "jonli" qiymatini solishtirib, kattasini bo'sh joyga
qo'yamiz. Shunda hali kerak bo'lgan elementni yozib yubormaymiz. nums2
tugaguncha davom etamiz; nums1 da qolganlari allaqachon o'z joyida.
"""

from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """Do not return anything, modify nums1 in-place instead."""
        i, j, k = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
