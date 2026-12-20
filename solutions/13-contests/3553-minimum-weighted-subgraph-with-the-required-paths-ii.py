"""
3553. Minimum Weighted Subgraph With the Required Paths II
https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths-ii/

Pattern: Binary-lifting LCA and the Steiner weight of three nodes
Time: O((n + q) log n)  Space: O(n log n)
Each query asks for the lightest connected subgraph that joins two
sources to one destination. n, q ≤ 1e5.

EN:
The required subgraph is the union of the three paths among src1,
src2, and dest. Its weight is half the sum of those three path
lengths, because every edge on that union is counted twice. Root the
tree, store depth, root distance, and binary-lifting ancestors, then
answer each path length from the lowest common ancestor.

UZ:
Kerakli qism graf src1, src2 va dest orasidagi uchta yo'lning
birlashmasidir. Uning og'irligi shu uch yo'l uzunligi yig'indisining
yarmi, chunki birlashmadagi har bir qirra ikki marta sanaladi.
Daraxtni ildizlaymiz, chuqurlik, ildiz masofasi va binary-lifting
ajdodlarini saqlaymiz, so'ng har bir yo'l uzunligini eng past umumiy
ajdod orqali hisoblaymiz.
"""

class Solution:
    def minimumWeight(
        self, edges: list[list[int]], queries: list[list[int]]
    ) -> list[int]:
        n = len(edges) + 1
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))

        LOG = n.bit_length()
        up = [[0] * n for _ in range(LOG)]
        depth = [0] * n
        dist = [0] * n
        parent = [-1] * n
        order = [0]
        parent[0] = 0
        for u in order:
            for v, w in g[u]:
                if parent[v] == -1:
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    dist[v] = dist[u] + w
                    order.append(v)
        up[0] = parent[:]
        up[0][0] = 0
        for k in range(1, LOG):
            prev = up[k - 1]
            cur = up[k]
            for v in range(n):
                cur[v] = prev[prev[v]]

        def lca(a: int, b: int) -> int:
            if depth[a] < depth[b]:
                a, b = b, a
            diff = depth[a] - depth[b]
            bit = 0
            while diff:
                if diff & 1:
                    a = up[bit][a]
                diff >>= 1
                bit += 1
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a = up[k][a]
                    b = up[k][b]
            return up[0][a]

        def path(a: int, b: int) -> int:
            return dist[a] + dist[b] - 2 * dist[lca(a, b)]

        ans = []
        for src1, src2, dest in queries:
            ans.append((path(src1, src2) + path(src1, dest) + path(src2, dest)) // 2)
        return ans
