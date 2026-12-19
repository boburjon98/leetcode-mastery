"""
4038. Count Integers Appearing in a Single Block
https://leetcode.com/problems/count-integers-appearing-in-a-single-block/

Pattern: Count contiguous blocks per value
Time: O(n)  Space: O(M) with M ≤ 100

EN:
A value is special iff all of its occurrences form one contiguous run
(exactly one block). Scan left to right and, at each block start
(i == 0 or nums[i] != nums[i-1]), increment that value's block count.
Answer = how many values have block count exactly 1.

UZ:
Qiymat special — barcha uchrashlari bitta uzluksiz blokda (bloklar soni 1).
Chapdan o'ngga skan: har blok boshida (i==0 yoki nums[i]!=nums[i-1])
shu qiymatning blok hisobini oshiramiz. Javob = blok hisobi aynan 1
bo'lgan qiymatlar soni.
"""

from collections import Counter
from typing import List


class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        cnt = Counter(x for i, x in enumerate(nums) if i == 0 or x != nums[i - 1])
        return sum(v == 1 for v in cnt.values())
