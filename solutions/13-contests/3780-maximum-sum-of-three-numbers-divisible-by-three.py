"""
3780. Maximum Sum of Three Numbers Divisible by Three
https://leetcode.com/problems/maximum-sum-of-three-numbers-divisible-by-three/

Pattern: Keep the largest values in each remainder bucket
Time: O(n log n)  Space: O(n)
Choose exactly three numbers whose sum is divisible by 3 and
maximize that sum. Return 0 if no such triple exists.
n ≤ 1e5, nums[i] ≤ 1e5.

EN:
Split the numbers by remainder modulo 3 and sort each group
from large to small. A sum is divisible by 3 only for three
equal remainders, or for one number of each remainder. Take the
three largest values inside a remainder when that group has at
least three numbers, and also take the largest value of each
remainder when every group is non-empty. The answer is the best
of those candidates, or 0 when none exists.

UZ:
Sonlarni 3 ga bo'lgandagi qoldiq bo'yicha ajratib, har bir
guruhni kattadan kichikka saralaymiz. Yig'indi 3 ga faqat uchta
bir xil qoldiqda, yoki har bir qoldiqdan bittadan son olinganda
bo'linadi. Guruhda kamida uchta son bo'lsa, shu qoldiqdagi eng
katta uchta qiymatni olamiz va har bir guruh bo'sh bo'lmasa,
har bir qoldiqning eng katta qiymatini ham olamiz. Javob shu
nomzodlarning eng kattasi, yoki hech biri bo'lmasa 0.
"""

from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        buckets = [[], [], []]
        for x in nums:
            buckets[x % 3].append(x)
        for b in buckets:
            b.sort(reverse=True)
        best = 0
        if len(buckets[0]) >= 3:
            best = max(best, sum(buckets[0][:3]))
        if len(buckets[1]) >= 3:
            best = max(best, sum(buckets[1][:3]))
        if len(buckets[2]) >= 3:
            best = max(best, sum(buckets[2][:3]))
        if buckets[0] and buckets[1] and buckets[2]:
            best = max(best, buckets[0][0] + buckets[1][0] + buckets[2][0])
        return best
