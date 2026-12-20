"""
3814. Maximum Capacity Within Budget
https://leetcode.com/problems/maximum-capacity-within-budget/

Pattern: Sort by cost and keep prefix best capacities
Time: O(n log n)  Space: O(n)
Choose at most two machines whose total cost is strictly below the
budget, and maximize their total capacity. n ≤ 1e5.

EN:
A single machine is allowed, so first take the best capacity whose
cost is already below the budget. For pairs, sort machines by cost
and remember, for every prefix, the best and second-best capacities
and which machines hold them. For each machine, binary search the
prefix of partners whose cost is small enough, then add that
machine's capacity to the best prefix capacity that belongs to a
different machine. The second best is used only when the best prefix
machine is the current machine itself.

UZ:
Bitta mashina ham mumkin, shuning uchun avval narxi byudjetdan
past bo'lgan eng yaxshi sig'imni olamiz. Juftliklar uchun
mashinalarni narx bo'yicha tartiblaymiz va har bir prefiksda eng
yaxshi hamda ikkinchi eng yaxshi sig'imni, ularni qaysi mashina
ushlashini eslab qolamiz. Har bir mashina uchun narxi yetarli
kichik sheriklar prefiksini ikkilik qidiruv bilan topamiz, so'ng
shu mashina sig'imiga boshqa mashinaga tegishli eng yaxshi prefiks
sig'imini qo'shamiz. Ikkinchi eng yaxshisi faqat eng yaxshi prefiks
mashinasi joriy mashinaning o'zi bo'lganda ishlatiladi.
"""

from typing import List


class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        n = len(costs)
        order = sorted(range(n), key=lambda i: costs[i])
        # prefix best and second-best capacity, with indices
        best_cap = [0] * (n + 1)
        best_idx = [-1] * (n + 1)
        second_cap = [0] * (n + 1)
        second_idx = [-1] * (n + 1)
        for k, i in enumerate(order, 1):
            best_cap[k] = best_cap[k - 1]
            best_idx[k] = best_idx[k - 1]
            second_cap[k] = second_cap[k - 1]
            second_idx[k] = second_idx[k - 1]
            cap = capacity[i]
            if cap > best_cap[k]:
                second_cap[k] = best_cap[k]
                second_idx[k] = best_idx[k]
                best_cap[k] = cap
                best_idx[k] = i
            elif cap > second_cap[k]:
                second_cap[k] = cap
                second_idx[k] = i

        ans = 0
        # at most two, including zero
        for i in range(n):
            if costs[i] < budget and capacity[i] > ans:
                ans = capacity[i]

        # pairs
        costs_sorted = [costs[i] for i in order]
        import bisect
        for i in range(n):
            limit = budget - costs[i]  # partner cost must be < limit
            k = bisect.bisect_left(costs_sorted, limit)
            if k == 0:
                continue
            if best_idx[k] != i:
                cand = capacity[i] + best_cap[k]
            elif second_idx[k] != -1:
                cand = capacity[i] + second_cap[k]
            else:
                continue
            if cand > ans:
                ans = cand
        return ans
