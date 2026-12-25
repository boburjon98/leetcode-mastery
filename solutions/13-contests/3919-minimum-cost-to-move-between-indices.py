"""
3919. Minimum Cost to Move Between Indices
https://leetcode.com/problems/minimum-cost-to-move-between-indices/

Pattern: Closest-neighbor prefix costs
Time: O(n + q)  Space: O(n)
Answer each query with the cheapest walk on a strictly increasing line.
n, q ≤ 1e5.

EN:
Because nums is strictly increasing, the distance from i to j is the
sum of the gaps between them. An adjacent step costs either 1, when
that neighbor is closest(i), or the gap itself. Every gap is at least
1, so an adjacent step never costs more than the gap. A jump over
several indices costs the full distance, which is at least the sum of
those adjacent steps. The cheapest route is therefore the adjacent
walk toward the target.

Compute closest(i) for every index, breaking ties toward the smaller
index. pref_right[i] is the cost of walking from 0 to i, taking cost 1
on a step x -> x+1 exactly when closest(x) is x+1. pref_left stores
the same walk in the opposite direction. A query from l to r is the
difference of the prefix that matches the travel direction. Equal
endpoints cost 0.

UZ:
nums qat'iy o'suvchi bo'lgani uchun i dan j gacha masofa ular
orasidagi farqlar yig'indisiga teng. Qo'shni qadam, agar o'sha qo'shni
closest(i) bo'lsa 1, aks holda farqning o'zi turadi. Har farq kamida
1, shuning uchun qo'shni qadam farqdan qimmat emas. Bir necha
indeksdan sakrash to'liq masofaga teng va bu qo'shni qadamlar
yig'indisidan kam emas. Eng arzon yo'l shuning uchun nishonga qarab
qo'shni yurish.

Har indeks uchun closest(i) ni hisoblaymiz, tenglikda kichikroq
indeksni olamiz. pref_right[i] — 0 dan i gacha yurish narxi: x -> x+1
qadami faqat closest(x) x+1 bo'lganda 1 turadi. pref_left xuddi shu
yurishni teskari yo'nalishda saqlaydi. l dan r ga so'rov yurish
yo'nalishiga mos prefiks farqi. Teng uchlar 0 turadi.
"""


class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        closest = [0] * n
        for i in range(n):
            if i == 0:
                closest[i] = 1
            elif i == n - 1:
                closest[i] = n - 2
            else:
                left_gap = nums[i] - nums[i - 1]
                right_gap = nums[i + 1] - nums[i]
                closest[i] = i - 1 if left_gap <= right_gap else i + 1
        pref_right = [0] * n
        pref_left = [0] * n
        for i in range(n - 1):
            gap = nums[i + 1] - nums[i]
            pref_right[i + 1] = pref_right[i] + (1 if closest[i] == i + 1 else gap)
            pref_left[i + 1] = pref_left[i] + (1 if closest[i + 1] == i else gap)
        ans = []
        for l, r in queries:
            if l <= r:
                ans.append(pref_right[r] - pref_right[l])
            else:
                ans.append(pref_left[l] - pref_left[r])
        return ans
