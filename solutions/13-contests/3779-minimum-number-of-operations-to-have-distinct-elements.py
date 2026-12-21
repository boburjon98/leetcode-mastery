"""
3779. Minimum Number of Operations to Have Distinct Elements
https://leetcode.com/problems/minimum-number-of-operations-to-have-distinct-elements/

Pattern: Longest distinct suffix, then groups of three
Time: O(n)  Space: O(n)
Each operation removes the first three remaining elements, or
every leftover element when fewer than three remain. Return
how many operations make the array empty or duplicate-free.
n ≤ 1e5, nums[i] ≤ 1e5.

EN:
Walk the array from the right and keep values already seen in
the suffix. The first repeated value marks the end of the
prefix that must be removed. If the whole array is distinct,
no operation is needed. Otherwise the kept suffix starts just
after that repeated index, and the number of operations is
the removed prefix length divided by 3, rounded up.

UZ:
Massivni o'ngdan yurib, suffiksda allaqachon ko'rilgan
qiymatlarni saqlaymiz. Birinchi takrorlangan qiymat olib
tashlanishi kerak bo'lgan prefiks oxirini belgilaydi. Butun
massiv farqli bo'lsa, amal kerak emas. Aks holda saqlanadigan
suffiks shu takror indeksdan keyin boshlanadi va amallar soni
olib tashlangan prefiks uzunligini 3 ga bo'lib, yuqoriga
yaxlitlashdir.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        seen = set()
        start = 0
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                start = i + 1
                break
            seen.add(nums[i])
        return (start + 2) // 3
