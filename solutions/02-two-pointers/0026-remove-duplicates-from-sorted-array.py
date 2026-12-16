"""
26. Remove Duplicates from Sorted Array
https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Pattern: Two Pointers — slow write / fast scan
Time: O(n)  Space: O(1)

EN:
Array is sorted, so duplicates sit next to each other. Keep a write index k:
walk once, and only copy a value when it differs from nums[k-1]. Return k —
the new length; the first k cells hold the unique prefix.

UZ:
Massiv tartiblangan — dublikatlar yonma-yon. yozuv indeksi k ni saqlaymiz:
bir marta yurib, faqat nums[k-1] dan farq qilganda yozamiz. k ni qaytaramiz —
yangi uzunlik; dastlabki k katakda noyob prefiks turadi.
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0
        for x in nums:
            if k == 0 or x != nums[k - 1]:
                nums[k] = x
                k += 1
        return k
