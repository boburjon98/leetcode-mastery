"""
3825. Longest Strictly Increasing Subsequence With Non-Zero Bitwise AND
https://leetcode.com/problems/longest-strictly-increasing-subsequence-with-non-zero-bitwise-and/

Pattern: Longest increasing subsequence per shared bit
Time: O(31 n log n)  Space: O(n)
Return the longest strictly increasing subsequence whose bitwise
AND is non-zero, or 0 if none exists. n ≤ 1e5, nums[i] ≤ 1e9.

EN:
A subsequence has a non-zero AND exactly when every chosen value
shares at least one set bit. For each bit, collect the values that
have that bit and compute the longest strictly increasing
subsequence with patience sorting. The best length over all bits
is the answer.

UZ:
Qism ketma-ketlikning AND qiymati faqat tanlangan har bir son
kamida bitta umumiy bitga ega bo'lganda nolga teng emas. Har bir
bit uchun shu bitga ega qiymatlarni yig'amiz va patience sorting
bilan eng uzun qat'iy o'suvchi qism ketma-ketlikni hisoblaymiz.
Barcha bitlar bo'yicha eng yaxshi uzunlik javobdir.
"""

from typing import List


class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        import bisect

        ans = 0
        for b in range(31):
            tails = []
            bit = 1 << b
            for x in nums:
                if x & bit:
                    i = bisect.bisect_left(tails, x)
                    if i == len(tails):
                        tails.append(x)
                    else:
                        tails[i] = x
            if len(tails) > ans:
                ans = len(tails)
        return ans
