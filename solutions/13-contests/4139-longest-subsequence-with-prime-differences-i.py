"""
4139. Longest Subsequence With Prime Differences I
https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/

Pattern: Greedy (smallest prime gap)
Time: O(1)  Space: O(1)

EN:
Good subsequence: adjacent *indices* differ by a prime. Smallest prime is 2,
so take every other index (0,2,4,...) — length ceil(n/2). Values do not matter.

UZ:
Yaxshi subsequence: qo'shni *indekslar* farqi tub. Eng kichik tub — 2,
shuning uchun har ikkinchi indeks (0,2,4,...) — uzunlik ceil(n/2).
Qiymatlar muhim emas.
"""

from typing import List


class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        return (len(nums) + 1) // 2
