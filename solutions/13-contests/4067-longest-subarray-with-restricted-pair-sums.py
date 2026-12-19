"""
4067. Longest Subarray With Restricted Pair Sums
https://leetcode.com/problems/longest-subarray-with-restricted-pair-sums/

Pattern: Frequency window + pair-count two pointers
Time: O(n · V)  Space: O(V)
V = max(nums); values are positive.

EN:
    A subarray is valid when no three values a,b,c satisfy a+b=c (equivalently:
    no pair sums to another value, and no pair differs by another value). Maintain
    a frequency array and, when inserting x, add the count of existing pairs that
    sum to x or differ by x. Grow right; if the bad-pair total becomes nonzero,
    drop one left element (symmetric count update). For this constraint the final
    window length is the answer.

UZ:
Subarray yaroqli, agar hech qanday a,b,c uchun a+b=c bo'lmasa (juftlik boshqa
qiymatga teng yig'indi yoki farq bermasin). Chastota massivi bilan oyna tutamiz:
x qo'shilganda x ga teng yig'indi yoki x farqli juftliklar sonini qo'shamiz.
O'ngni oshiramiz; bad total > 0 bo'lsa chapdan bitta element tashlaymiz. Shu
cheklov uchun yakuniy oyna uzunligi — javob.
"""

from typing import List


class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        def count(x):
            return sum(
                cnt[y] * cnt[x - y] if y != x - y else cnt[y] * (cnt[y] - 1) // 2
                for y in range(1, x // 2 + 1)
            ) + sum(cnt[y] * cnt[x + y] for y in range(1, len(cnt) - x))

        cnt = [0] * (max(nums) + 1)
        left = total = 0
        for x in nums:
            total += count(x)
            cnt[x] += 1
            if total:
                cnt[nums[left]] -= 1
                total -= count(nums[left])
                left += 1
        return len(nums) - left
