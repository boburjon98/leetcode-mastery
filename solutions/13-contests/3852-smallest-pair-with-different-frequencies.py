"""
3852. Smallest Pair With Different Frequencies
https://leetcode.com/problems/smallest-pair-with-different-frequencies/

Pattern: Frequency map + sorted unique scan
Time: O(n + u^2)  Space: O(u)
Smallest x, then smallest y > x, whose frequencies differ. Else [-1, -1].
n, nums[i] ≤ 100.

EN:
Count frequencies and sort the distinct values. Scan pairs in increasing
x, and for each x increasing y. The first pair with different frequencies
is the required answer. If every pair shares a frequency, return [-1, -1].

UZ:
Chastotalarni sanab, noyob qiymatlarni saralaymiz. Juftlarni o'suvchi x,
har x uchun o'suvchi y tartibida ko'ramiz. Chastotasi farq qiladigan
birinchi juft — javob. Hamma juft bir xil chastotada bo'lsa [-1, -1].
"""

from collections import Counter
from typing import List


class Solution:
    def minDistinctFreqPair(self, nums: List[int]) -> List[int]:
        freq = Counter(nums)
        vals = sorted(freq)
        for i, x in enumerate(vals):
            for y in vals[i + 1 :]:
                if freq[x] != freq[y]:
                    return [x, y]
        return [-1, -1]
