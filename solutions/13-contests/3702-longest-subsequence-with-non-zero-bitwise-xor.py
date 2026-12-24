"""
3702. Longest Subsequence With Non-Zero Bitwise XOR
https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/

Pattern: Use the whole array, or drop one nonzero value
Time: O(n)  Space: O(1)
Return the longest subsequence whose XOR is nonzero, or 0.
n ≤ 1e5.

EN:
If the XOR of every element is already nonzero, the whole array
is the longest valid subsequence. If that XOR is zero, dropping
one element changes the XOR to the dropped value. Dropping a
nonzero value therefore leaves a subsequence of length n-1 with
nonzero XOR, and no longer subsequence exists. If every value is
zero, every subsequence XORs to zero, so the answer is 0.

UZ:
Barcha elementlar XOR i allaqachon nolga teng bo'lmasa, butun
massiv eng uzun yaroqli ketma-ketlik. XOR nol bo'lsa, bitta
elementni tashlash XOR ni tashlangan qiymatga o'zgartiradi.
Nolga teng bo'lmagan qiymatni tashlash uzunligi n-1 va XOR i
nolga teng bo'lmagan ketma-ketlik qoldiradi, undan uzuni yo'q.
Barcha qiymatlar nol bo'lsa, har bir ketma-ketlik XOR i nol,
shuning uchun javob 0.
"""

from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        x = 0
        nonzero = False
        for v in nums:
            x ^= v
            if v != 0:
                nonzero = True
        if x != 0:
            return len(nums)
        if nonzero:
            return len(nums) - 1
        return 0
