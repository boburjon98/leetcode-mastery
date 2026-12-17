"""
3892. Minimum Operations to Achieve At Least K Peaks
https://leetcode.com/problems/minimum-operations-to-achieve-at-least-k-peaks/

Pattern: Circular house-robber DP on peak costs
Time: O(n·k)  Space: O(n+k)
Peaks on a circle cannot be adjacent; only increments allowed.

EN:
    cost[i] = raises needed so nums[i] > both circular neighbors. If k=0
    → 0; if k > n//2 → −1. Solve linear non-adjacent take/skip DP twice:
    never take index 0, or take index 0 and drop its two neighbors.

UZ:
cost[i] — nums[i] ni ikkala qo'shnidan katta qilish uchun oshirishlar.
k=0 → 0; k > n//2 → −1. Chiziqli take/skip DP ni ikki marta: 0-indeksni
olmasdan, yoki 0 ni olib uning ikki qo'shnisini tashlab.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return 0
        if k > n // 2:
            return -1
        INF = 10**18
        cost = [0] * n
        for i in range(n):
            prev = nums[(i - 1) % n]
            nxt = nums[(i + 1) % n]
            cost[i] = max(0, max(prev, nxt) + 1 - nums[i])

        def linear(c: List[int], need: int) -> int:
            m = len(c)
            if need == 0:
                return 0
            if need < 0 or need > (m + 1) // 2:
                return INF
            prev_skip = [INF] * (need + 1)
            prev_take = [INF] * (need + 1)
            prev_skip[0] = 0
            for i in range(m):
                skip = [INF] * (need + 1)
                take = [INF] * (need + 1)
                for j in range(need + 1):
                    best = (
                        prev_skip[j]
                        if prev_skip[j] < prev_take[j]
                        else prev_take[j]
                    )
                    if best < INF:
                        skip[j] = best
                    if j > 0 and prev_skip[j - 1] < INF:
                        take[j] = prev_skip[j - 1] + c[i]
                prev_skip, prev_take = skip, take
            return (
                prev_skip[need]
                if prev_skip[need] < prev_take[need]
                else prev_take[need]
            )

        ans = linear(cost[1:], k)
        ans = min(ans, cost[0] + linear(cost[2 : n - 1], k - 1))
        return -1 if ans >= INF else ans
