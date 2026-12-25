"""
3559. Number of Ways to Assign Edge Weights II
https://leetcode.com/problems/number-of-ways-to-assign-edge-weights-ii/

Pattern: Binary lifting distance, then 2^(d-1) odd assignments
Time: O((n + q) log n)  Space: O(n log n)
Assign each tree edge weight 1 or 2. For each query, count the
assignments that make the path cost odd, modulo 1e9+7.
n, q ≤ 1e5. Nodes are labeled from 1.

EN:
Weight 2 is even, so the path cost is odd exactly when an odd
number of path edges receive weight 1. A path of length 0 has
cost 0 and no valid assignment. For a path of length d ≥ 1,
exactly half of the 2^d assignments have an odd number of ones,
which is 2^(d-1). Root the tree at node 1, store depth and
binary-lifting ancestors, and compute each query distance as
depth[u] + depth[v] - 2 * depth[lca(u, v)].

UZ:
2 og'irligi juft, shuning uchun yo'l narxi faqat yo'ldagi toq
sondagi qirralar 1 olganda toq bo'ladi. Uzunligi 0 bo'lgan
yo'lning narxi 0 va yaroqli tayinlash yo'q. Uzunligi d ≥ 1
bo'lgan yo'lda 2^d ta tayinlashning yarmi toq sonda birga ega,
ya'ni 2^(d-1). Daraxtni 1-tugunda ildizlaymiz, chuqurlik va
ikkilik ko'tarish ajdodlarini saqlaymiz va har bir so'rov
masofasini depth[u] + depth[v] - 2 * depth[lca(u, v)] bilan
hisoblaymiz.
"""

from typing import List


class Solution:
    def assignEdgeWeights(
        self, edges: List[List[int]], queries: List[List[int]]
    ) -> List[int]:
        MOD = 10**9 + 7
        n = len(edges) + 1
        g = [[] for _ in range(n + 1)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        log = max(1, n.bit_length())
        up = [[0] * (n + 1) for _ in range(log)]
        depth = [0] * (n + 1)
        parent = [0] * (n + 1)
        parent[1] = 1
        order = [1]
        for u in order:
            for v in g[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                depth[v] = depth[u] + 1
                order.append(v)
        for i in range(1, n + 1):
            up[0][i] = parent[i]
        for k in range(1, log):
            prev = up[k - 1]
            cur = up[k]
            for i in range(1, n + 1):
                cur[i] = prev[prev[i]]

        def lca(u: int, v: int) -> int:
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            step = 0
            while diff:
                if diff & 1:
                    u = up[step][u]
                diff >>= 1
                step += 1
            if u == v:
                return u
            for k in range(log - 1, -1, -1):
                if up[k][u] != up[k][v]:
                    u = up[k][u]
                    v = up[k][v]
            return up[0][u]

        ans = []
        for u, v in queries:
            d = depth[u] + depth[v] - 2 * depth[lca(u, v)]
            ans.append(0 if d == 0 else pow(2, d - 1, MOD))
        return ans
