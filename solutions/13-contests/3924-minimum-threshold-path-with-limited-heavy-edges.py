"""
3924. Minimum Threshold Path With Limited Heavy Edges
https://leetcode.com/problems/minimum-threshold-path-with-limited-heavy-edges/

Pattern: Binary search + 0-1 BFS
Time: O((n+m) log W)  Space: O(n+m)
Minimize T so a path uses ≤ k edges with weight > T.

EN:
    Binary-search T. For fixed T, light edges (w≤T) cost 0 and heavy cost 1.
    0-1 BFS (deque: light → front, heavy → back) finds min heavy-edge count.
    Feasible iff dist[target] ≤ k. Answer smallest feasible T (or -1).

UZ:
T ni binary-search. T uchun yengil (w≤T) narxi 0, og'ir 1. 0-1 BFS
(deque: yengil → old, og'ir → orqa) minimal og'ir qirralar sonini topadi.
Yaroqli: dist[target] ≤ k. Eng kichik yaroqli T (yoki -1).
"""

from collections import deque
from typing import List


class Solution:
    def minimumThreshold(
        self, n: int, edges: List[List[int]], source: int, target: int, k: int
    ) -> int:
        if source == target:
            return 0
        adj: List[List[tuple[int, int]]] = [[] for _ in range(n)]
        max_w = 0
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
            if w > max_w:
                max_w = w

        def check(T: int) -> bool:
            dist = [k + 1] * n
            dist[source] = 0
            dq = deque([source])
            while dq:
                u = dq.popleft()
                du = dist[u]
                for v, w in adj[u]:
                    add = 0 if w <= T else 1
                    nd = du + add
                    if nd < dist[v] and nd <= k:
                        dist[v] = nd
                        if add == 0:
                            dq.appendleft(v)
                        else:
                            dq.append(v)
            return dist[target] <= k

        if not check(max_w):
            return -1
        lo, hi = 0, max_w
        ans = max_w
        while lo <= hi:
            mid = (lo + hi) // 2
            if check(mid):
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans
