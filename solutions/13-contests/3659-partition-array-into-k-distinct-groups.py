"""
3659. Partition Array Into K-Distinct Groups
https://leetcode.com/problems/partition-array-into-k-distinct-groups/

Pattern: Cap every frequency by the number of groups
Time: O(n)  Space: O(n)
Split the array into groups of exactly k distinct values,
using every element once. n ≤ 1e5, 1 ≤ k ≤ n.

EN:
The length must be divisible by k, otherwise some elements
would be left over. That gives n / k groups. A value cannot
sit twice in one group, so no value may appear more often
than the number of groups. The bound is also enough: if every
frequency is at most the group count, the copies of each
value can be spread across different groups and the remaining
slots filled with other values.

UZ:
Uzunlik k ga bo'linishi kerak, aks holda ba'zi elementlar
ortib qoladi. Bu n / k ta guruh beradi. Bir qiymat bitta
guruhda ikki marta tura olmaydi, shuning uchun hech bir
qiymat guruhlar sonidan ko'p marta uchramasligi kerak. Bu
chegara yetarli ham: har bir chastota guruhlar sonidan
oshmasa, har bir qiymatning nusxalari turli guruhlarga
tarqatiladi va qolgan joylar boshqa qiymatlar bilan to'ladi.
"""


from typing import List
from collections import Counter


class Solution:
    def partitionArray(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        if n % k:
            return False
        m = n // k
        return max(Counter(nums).values()) <= m
