"""
3562. Maximum Profit from Trading Stocks with Discounts
https://leetcode.com/problems/maximum-profit-from-trading-stocks-with-discounts/

Pattern: Tree knapsack with a parent-bought discount state
Time: O(n * budget^2)  Space: O(n * budget)
Buy each stock at most once. A child pays half price only when the
direct boss also buys. n, budget ≤ 160.

EN:
Each employee has two knapsacks for the subtree: one when this
employee does not buy, so children pay full price, and one when this
employee does buy, so children pay half. Merge child knapsacks by
budget, then for each parent state decide whether the employee skips
or buys at the price that parent state implies. The CEO has no boss,
so the answer is the best profit in the CEO knapsack for parent not
buying.

UZ:
Har bir xodimning qism daraxti uchun ikkita ryukzak bor: xodim
sotib olmasa, bolalar to'liq narx to'laydi; xodim sotib olsa,
bolalar yarim narx to'laydi. Bola ryukzaklarini byudjet bo'yicha
birlashtiramiz, so'ng har bir ota holati uchun xodim o'tkazib
yuboradimi yoki shu holatdagi narxda sotib oladimi, tanlaymiz.
Bosh direktorning boshlig'i yo'q, shuning uchun javob ota sotib
olmagan CEO ryukzagidagi eng yaxshi foydadir.
"""

from typing import List


class Solution:
    def maxProfit(self, n: int, present: List[int], future: List[int], hierarchy: List[List[int]],
                  budget: int) -> int:
        children = [[] for _ in range(n)]
        for u, v in hierarchy:
            children[u - 1].append(v - 1)
        B = budget
        NEG = -10**9

        def merge(a, b):
            c = [NEG] * (B + 1)
            for i in range(B + 1):
                if a[i] == NEG:
                    continue
                ai = a[i]
                for j in range(B - i + 1):
                    if b[j] == NEG:
                        continue
                    val = ai + b[j]
                    if val > c[i + j]:
                        c[i + j] = val
            return c

        def dfs(u):
            # skip|u bought? no|: children combined when parent (u) did not buy
            # buy_child|u bought|: children combined when u did buy
            skip = [0] + [NEG] * B
            bought = [0] + [NEG] * B
            for v in children[u]:
                child_skip, child_buy = dfs(v)
                skip = merge(skip, child_skip)
                bought = merge(bought, child_buy)

            # state returned: parent of u did not buy / did buy
            res = []
            for parent_bought in (False, True):
                dp = skip[:]  # u does not buy
                price = present[u] // 2 if parent_bought else present[u]
                profit = future[u] - price
                if price <= B:
                    for cap in range(price, B + 1):
                        if bought[cap - price] == NEG:
                            continue
                        val = bought[cap - price] + profit
                        if val > dp[cap]:
                            dp[cap] = val
                res.append(dp)
            return res[0], res[1]

        return max(dfs(0)[0])
