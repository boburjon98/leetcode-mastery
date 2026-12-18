"""
4040. Minimum Operations to Form Subset Sum I
https://leetcode.com/problems/minimum-operations-to-form-subset-sum-i/

Pattern: Per-element BFS + 0/1 knapsack
Time: O(n · S · R)  Space: O(S + R)
Each x may be doubled or halved, multiplies before divides. Min ops so a
subset sums to sum; else -1. n ≤ 100, sum ≤ 5000, nums[i] ≤ 500.

EN:
For each element, BFS the values reachable by 2·x and floor(x/2), but once
a divide is used that element may only divide further. Keep the cheapest
cost of every reachable value ≤ sum. Mixing both directions never beats
the one-way cost, yet the BFS still enumerates every legal value. Then
0/1 knapsack: dp[s] is the min operations to make subset sum s. For each
element, try each (value, cost) against the previous dp. Return -1 if
dp[sum] stays infinite.

UZ:
Har element uchun 2·x va floor(x/2) bilan yetiladigan qiymatlarni BFS
qilamiz; bir marta bo'lingach faqat bo'lish mumkin. sum dan oshmagan har
qiymatning eng arzon narxini saqlaymiz. Keyin 0/1 knapsack: dp[s] —
subset yig'indisi s bo'lishi uchun minimal amallar. Har elementning
(qiymat, narx) juftlarini oldingi dp ga qo'llaymiz. dp[sum] cheksiz
qolsa -1.
"""

from collections import deque
from typing import List


class Solution:
    def minOperations(self, nums: List[int], sum: int) -> int:
        INF = 10**9
        dp = [INF] * (sum + 1)
        dp[0] = 0
        for x in nums:
            best = {x: 0}
            q = deque([(x, 0, False)])
            while q:
                val, cost, divided = q.popleft()
                if not divided:
                    doubled = val * 2
                    if doubled <= sum * 2 and best.get(doubled, INF) > cost + 1:
                        best[doubled] = cost + 1
                        q.append((doubled, cost + 1, False))
                halved = val // 2
                if halved >= 1 and best.get(halved, INF) > cost + 1:
                    best[halved] = cost + 1
                    q.append((halved, cost + 1, True))
            opts = [(v, c) for v, c in best.items() if v <= sum]
            ndp = dp[:]
            for s in range(sum + 1):
                base = dp[s]
                if base >= INF:
                    continue
                for val, cost in opts:
                    ns = s + val
                    if ns <= sum and base + cost < ndp[ns]:
                        ndp[ns] = base + cost
            dp = ndp
        return -1 if dp[sum] >= INF else dp[sum]
