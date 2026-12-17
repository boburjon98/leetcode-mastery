"""
3866. First Unique Even Element
https://leetcode.com/problems/first-unique-even-element/

Pattern: Frequency table + scan
Time: O(n)  Space: O(n)
First even value (by index) with frequency 1; else -1.

EN:
    Count all values, then scan left-to-right. Return the first even x
    with cnt[x] == 1. If none, return -1.

UZ:
Barcha qiymatlarni sanaymiz, keyin chapdan o'ngga skan qilamiz.
cnt[x]==1 bo'lgan birinchi juft x ni qaytaramiz. Yo'q bo'lsa -1.
"""

from collections import Counter
from typing import List


class Solution:
    def firstUniqueEven(self, nums: List[int]) -> int:
        c = Counter(nums)
        for x in nums:
            if x % 2 == 0 and c[x] == 1:
                return x
        return -1
