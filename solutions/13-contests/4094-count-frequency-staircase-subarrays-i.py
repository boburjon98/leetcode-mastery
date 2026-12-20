"""
4094. Count Frequency Staircase Subarrays I
https://leetcode.com/problems/count-frequency-staircase-subarrays-i/

Pattern: Fix the left end and track first-occurrence ranks
Time: O(n^2)  Space: O(n)
A subarray is a frequency staircase when its distinct values, in
first-occurrence order, appear 1, 2, 3, ..., k times. n ≤ 1500.

EN:
Fix the left endpoint and extend the right endpoint. The first time
a value appears, give it the next rank. Keep a count of values whose
current frequency is not equal to that rank. A new value starts at
frequency 1, so it is mismatched unless its rank is 1. An existing
value that already matched its rank becomes mismatched when its
count grows, and a value that was one short becomes matched when
the count reaches the rank. The subarray is a staircase exactly
when that mismatch count is zero.

UZ:
Chap chekkani mahkamlab, o'ng chekkani kengaytiramiz. Qiymat birinchi
marta paydo bo'lganda unga keyingi tartib raqamini beramiz. Joriy
chastotasi shu tartibga teng bo'lmagan qiymatlar sonini saqlaymiz.
Yangi qiymat 1 chastota bilan boshlanadi, shuning uchun tartibi 1
bo'lmasa, u mos kelmaydi. Tartibiga allaqachon mos kelgan qiymat
soni oshganda mos kelmay qoladi, bittasi yetishmagan qiymat esa son
tartibga yetganda mos keladi. Qism massiv aynan shu nomuvofiqlik
soni nol bo'lganda zinapoyadir.
"""


class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for l in range(n):
            freq = {}
            rank = {}
            bad = 0
            distinct = 0
            for r in range(l, n):
                x = nums[r]
                if x not in freq:
                    distinct += 1
                    freq[x] = 1
                    rank[x] = distinct
                    if freq[x] != rank[x]:
                        bad += 1
                else:
                    old = freq[x]
                    if old == rank[x]:
                        bad += 1
                    freq[x] = old + 1
                    if freq[x] == rank[x]:
                        bad -= 1
                if bad == 0:
                    ans += 1
        return ans
