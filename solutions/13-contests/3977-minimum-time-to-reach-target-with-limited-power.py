"""
3977. Minimum Time to Reach Target With Limited Power
https://leetcode.com/problems/minimum-time-to-reach-target-with-limited-power/

Pattern: Dijkstra on (node, remaining power)
Time: O((n+m)·P·log(n·P))  Space: O(n·P)
Min time to target; among those paths, max leftover power.

EN:
    dist[u][p] = min time to reach u with p power left. Heap stores
    (time, -power, u) so equal time prefers more power. Leaving u costs
    cost[u]; first pop of target is optimal. source==target → [0, power].

UZ:
dist[u][p] — u ga p quvvat bilan yetishning min vaqti. Heap (time, -power, u)
bir xil vaqtda ko'proq quvvatni afzal ko'radi. u dan chiqish cost[u] oladi;
target birinchi pop — optimal. source==target → [0, power].
"""

from heapq import heappop, heappush
from math import inf
from typing import List


class Solution:
    def minTimeMaxPower(
        self,
        n: int,
        edges: List[List[int]],
        power: int,
        cost: List[int],
        source: int,
        target: int,
    ) -> List[int]:
        g: List[List[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, t in edges:
            g[u].append((v, t))

        dist = [[inf] * (power + 1) for _ in range(n)]
        dist[source][power] = 0
        pq = [(0, -power, source)]
        while pq:
            d, neg_p, u = heappop(pq)
            p = -neg_p
            if u == target:
                return [d, p]
            if d > dist[u][p] or p < cost[u]:
                continue
            p -= cost[u]
            for v, t in g[u]:
                nd = d + t
                if nd < dist[v][p]:
                    dist[v][p] = nd
                    heappush(pq, (nd, -p, v))
        return [-1, -1]
