"""
4041. Minimum Operations to Form Subset Sum II
https://leetcode.com/problems/minimum-operations-to-form-subset-sum-ii/

Pattern: Per-element BFS + 0/1 knapsack
Time: O(n · LIMIT · S)  Space: O(n · LIMIT + S)
Each x → 2x or ⌊x/2⌋ any order; min ops so some subset sums to target.

EN:
    BFS from each nums[i] over *2 and //2 within a LIMIT to get (value, cost)
    options ≤ target. Group knapsack: use each element's options at most once
    to reach exactly sum; return −1 if impossible.

UZ:
Har nums[i] dan *2 va //2 BFS (LIMIT ichida) — (qiymat, narx) variantlar.
Guruh knapsack: har elementni bir marta ishlatib exactly sum ga yetamiz;
imkonsiz bo'lsa −1.
"""

from collections import deque
from typing import List


class Solution:
    def minOperations(self, nums: List[int], sum: int) -> int:
        target = sum
        LIMIT = min(max(target, max(nums)) * 2 + 5, 20000)
        items: list[list[tuple[int, int]]] = []

        for x in nums:
            dist = {x: 0}
            q = deque([x])
            while q:
                u = q.popleft()
                d = dist[u]
                for v in (u * 2, u // 2):
                    if 1 <= v <= LIMIT and v not in dist:
                        dist[v] = d + 1
                        q.append(v)
            items.append([(v, c) for v, c in dist.items() if v <= target])

        INF = 10**9
        dp = [INF] * (target + 1)
        dp[0] = 0
        for opts in items:
            ndp = dp[:]
            for s in range(target + 1):
                base = dp[s]
                if base >= INF:
                    continue
                for val, c in opts:
                    ns = s + val
                    if ns > target:
                        continue
                    nv = base + c
                    if nv < ndp[ns]:
                        ndp[ns] = nv
            dp = ndp

        return -1 if dp[target] >= INF else dp[target]
