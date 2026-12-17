"""
3928. Minimum Cost to Buy Apples II
https://leetcode.com/problems/minimum-cost-to-buy-apples-ii/

Pattern: Dijkstra ×2 (empty go / loaded return)
Time: O(n·(n + E log n))  Space: O(n + E)
Buy locally or travel empty to j, buy, return loaded (cost×taxi).

EN:
    Build g0 with road costs and g1 with cost×taxi. For each start i, run
    Dijkstra on both graphs; ans[i] = min over j of dist_empty[j] + prices[j]
    + dist_loaded[j] (j=i covers buying locally).

UZ:
g0 — yo'l narxi, g1 — cost×taxi. Har bir start i uchun ikkala grafda
Dijkstra; ans[i] = min_j dist_bo'sh[j] + prices[j] + dist_yuk[j] (j=i —
mahalliy sotib olish).
"""

import heapq
from typing import List


class Solution:
    def minCost(
        self, n: int, prices: List[int], roads: List[List[int]]
    ) -> List[int]:
        INF = 10**30
        g0 = [[] for _ in range(n)]
        g1 = [[] for _ in range(n)]
        for u, v, c, t in roads:
            g0[u].append((v, c))
            g0[v].append((u, c))
            w = c * t
            g1[u].append((v, w))
            g1[v].append((u, w))

        def dijk(g: List, src: int) -> List:
            dist = [INF] * n
            dist[src] = 0
            pq = [(0, src)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in g[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return dist

        ans = [0] * n
        for i in range(n):
            de = dijk(g0, i)
            dl = dijk(g1, i)
            best = prices[i]
            for j in range(n):
                s = de[j] + dl[j] + prices[j]
                if s < best:
                    best = s
            ans[i] = best
        return ans
