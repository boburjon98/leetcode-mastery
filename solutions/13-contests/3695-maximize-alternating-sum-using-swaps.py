"""
3695. Maximize Alternating Sum Using Swaps
https://leetcode.com/problems/maximize-alternating-sum-using-swaps/

Pattern: Union swappable indices, then place the largest values on even slots
Time: O((n + m) log n)  Space: O(n)
The alternating sum adds even indices and subtracts odd indices.
Each swap pair may be used any number of times. n ≤ 1e5,
swaps ≤ 1e5, nums[i] ≤ 1e9.

EN:
Swaps that share an index can move values anywhere inside the
same connected component, so union the endpoints of every swap.
Inside one component, the even indices should receive the
largest values and the odd indices the remaining smaller values.
Sort the component values from large to small, add the first
even-count values, and subtract the rest. Summing those
component contributions gives the maximum alternating sum.

UZ:
Umumiy indeksga ega almashtirishlar qiymatlarni bir bog'langan
komponent ichida istalgan joyga ko'chira oladi, shuning uchun
har bir almashtirishning uchlarini birlashtiramiz. Bitta
komponent ichida juft indekslar eng katta qiymatlarni, toq
indekslar esa qolgan kichikroq qiymatlarni olishi kerak.
Komponent qiymatlarini kattadan kichikka saralab, juft indekslar
sonicha birinchi qiymatlarni qo'shamiz va qolganini ayiramiz.
Shu komponent hissalarining yig'indisi maksimal navbatma-navbat
yig'indini beradi.
"""

from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int], swaps: List[List[int]]) -> int:
        n = len(nums)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in swaps:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        groups = {}
        for i in range(n):
            groups.setdefault(find(i), []).append(i)

        ans = 0
        for idxs in groups.values():
            vals = sorted((nums[i] for i in idxs), reverse=True)
            even = sum(1 for i in idxs if i % 2 == 0)
            ans += sum(vals[:even]) - sum(vals[even:])
        return ans
