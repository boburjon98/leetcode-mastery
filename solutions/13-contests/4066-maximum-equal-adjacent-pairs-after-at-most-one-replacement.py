"""
4066. Maximum Equal Adjacent Pairs After at Most One Replacement
https://leetcode.com/problems/maximum-equal-adjacent-pairs-after-at-most-one-replacement/

Pattern: Adjacent pair counts
Time: O(n + U)  Space: O(U)  (U = distinct neighbor pairs)
Replace every x with y once; equal adjacent pairs only grow by edges {x,y}.

EN:
    Count already-equal adjacent pairs. For every unequal neighbor pair,
    record how often values a and b touch. Replacing x→y turns those
    touches into equals and never breaks an existing equal pair, so the
    best gain is the max touch count.

UZ:
Allaqachon teng qo'shni juftliklarni sanaymiz. Teng bo'lmagan qo'shnilar
uchun a va b necha marta yonma-yonligini yozamiz. x→y almashtirish shu
juftliklarni teng qiladi va mavjud teng juftni buzmaydi — eng katta gain.
"""

from collections import defaultdict
from typing import List


class Solution:
    def maxEqualAdjacentPairs(self, nums: List[int]) -> int:
        n = len(nums)
        base = 0
        adj: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
        for i in range(n - 1):
            a, b = nums[i], nums[i + 1]
            if a == b:
                base += 1
            else:
                adj[a][b] += 1
                adj[b][a] += 1
        best = base
        for ctr in adj.values():
            for gain in ctr.values():
                if base + gain > best:
                    best = base + gain
        return best
