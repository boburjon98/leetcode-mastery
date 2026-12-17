"""
3952. Maximum Total Value of Covered Indices
https://leetcode.com/problems/maximum-total-value-of-covered-indices/

Pattern: Token DP (stay vs move-left)
Time: O(n)  Space: O(1)
Each token moves left at most once; maximize sum of covered nums.

EN:
    Process tokens left-to-right. stay = best if this token stays; move = best
    if it covers p-1. When prev token was at p-1, moving only works if that
    token already moved away. Take max(stay, move) at the end.

UZ:
Tokerlarni chapdan o'ngga ishlaymiz. stay — shu yerda qolish; move — p-1 ni
qoplash. Oldingi toker p-1 da bo'lsa, move faqat u allaqachon ketganida.
Oxirida max(stay, move).
"""

from typing import List


class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        toks = [i for i, c in enumerate(s) if c == "1"]
        if not toks:
            return 0
        NEG = -(10**18)
        p0 = toks[0]
        stay = nums[p0]
        move = nums[p0 - 1] if p0 > 0 else NEG
        for idx in range(1, len(toks)):
            p = toks[idx]
            prev = toks[idx - 1]
            prev_best = stay if stay > move else move
            new_stay = prev_best + nums[p]
            new_move = NEG
            if p > 0:
                if prev == p - 1:
                    new_move = stay
                    if move > NEG:
                        new_move = max(new_move, move + nums[p - 1])
                else:
                    new_move = prev_best + nums[p - 1]
            stay, move = new_stay, new_move
        return stay if stay > move else move
