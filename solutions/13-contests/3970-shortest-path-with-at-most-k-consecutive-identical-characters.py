"""
3970. Shortest Path With At Most K Consecutive Identical Characters
https://leetcode.com/problems/shortest-path-with-at-most-k-consecutive-identical-characters/

Pattern: Dijkstra on node and current identical-label run length
Time: O((n + m) k log(n k))  Space: O(n k + m)
A path from 0 to n - 1 may revisit nodes, but the concatenated
labels may not contain more than k identical characters in a row.
n, m ≤ 5e4, k ≤ 50.

EN:
The state is the current node and how many times its label has
just repeated. The start state is node 0 with run length 1.
Dijkstra expands the cheapest state first. Moving to a neighbor
with the same label increases the run by 1 and is discarded when
that run would exceed k. A different label resets the run to 1.
The first time node n - 1 is settled, its distance is the answer.
If no state at n - 1 is reachable, the answer is -1.

UZ:
Holat — joriy tugun va uning yorlig'i ketma-ket necha marta
takrorlangani. Boshlang'ich holat 0-tugun va yugurish uzunligi 1.
Dijkstra eng arzon holatni birinchi kengaytiradi. Bir xil
yorliqli qo'shniga o'tish yugurishni 1 ga oshiradi va yugurish
k dan oshsa, bu o'tish tashlanadi. Boshqa yorliq yugurishni 1 ga
qaytaradi. n - 1 tuguni birinchi marta yakunlanganda uning
masofasi javobdir. n - 1 dagi hech bir holatga yetib
bo'lmasa, javob -1.
"""

import heapq
from typing import List


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
        inf = 10**18
        dist = [[inf] * (k + 1) for _ in range(n)]
        dist[0][1] = 0
        pq = [(0, 0, 1)]
        while pq:
            d, u, c = heapq.heappop(pq)
            if d != dist[u][c]:
                continue
            if u == n - 1:
                return d
            lu = labels[u]
            for v, w in g[u]:
                if labels[v] == lu:
                    nc = c + 1
                    if nc > k:
                        continue
                else:
                    nc = 1
                nd = d + w
                if nd < dist[v][nc]:
                    dist[v][nc] = nd
                    heapq.heappush(pq, (nd, v, nc))
        ans = min(dist[n - 1][1:])
        return -1 if ans >= inf else ans
