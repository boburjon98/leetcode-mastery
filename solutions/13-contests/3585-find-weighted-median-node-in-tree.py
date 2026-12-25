"""
3585. Find Weighted Median Node in Tree
https://leetcode.com/problems/find-weighted-median-node-in-tree/

Pattern: Binary lifting to the first path node at half the weight
Time: O((n + q) log n)  Space: O(n log n)
For each query path, return the first node whose distance from the
start is at least half of the total path weight. n, q ≤ 1e5.

EN:
Root the tree at 0 and store parent, depth, and weighted distance
from the root. Binary lifting then answers ancestor jumps. For a
query from u to v, the path weight is the two root distances minus
twice the lowest common ancestor distance. If the distance from u
up to that ancestor already reaches half the path weight, lift from
u to the last node that is still short of the half, then take its
parent. Otherwise the median lies below the ancestor toward v, so
lift from v to the shallowest node whose prefix from u has reached
the half. The same node is returned when the endpoints are equal.

UZ:
Daraxtni 0 da ildizlab, ota, chuqurlik va ildizdan og'irlikli
masofani saqlaymiz. Ikkilik ko'tarish ajdod sakrashlariga javob
beradi. u dan v ga so'rov uchun yo'l og'irligi ikki ildiz
masofasidan eng past umumiy ajdod masofasining ikki baravarini
ayirishdir. u dan shu ajdodgacha masofa yo'l og'irligining yarmiga
yetgan bo'lsa, u dan hali yarmidan kam qolgan oxirgi tugungacha
ko'tariladi va uning otasi olinadi. Aks holda median ajdoddan v
tomonda yotadi, shuning uchun v dan u dan kelgan prefiks yarmiga
yetgan eng sayoz tugungacha ko'tariladi. Uchlar teng bo'lsa, o'sha
tugun qaytariladi.
"""

from typing import List


class Solution:
    def findMedian(
        self, n: int, edges: List[List[int]], queries: List[List[int]]
    ) -> List[int]:
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))

        LOG = n.bit_length()
        up = [[-1] * n for _ in range(LOG)]
        depth = [0] * n
        dist = [0] * n
        parent = [-1] * n
        stack = [0]
        order = []
        while stack:
            u = stack.pop()
            order.append(u)
            for v, w in adj[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                depth[v] = depth[u] + 1
                dist[v] = dist[u] + w
                stack.append(v)
        for i in range(n):
            up[0][i] = parent[i]
        for k in range(1, LOG):
            prev = up[k - 1]
            cur = up[k]
            for i in range(n):
                p = prev[i]
                cur[i] = -1 if p == -1 else prev[p]

        def jump(u: int, steps: int) -> int:
            k = 0
            while steps:
                if steps & 1:
                    u = up[k][u]
                steps >>= 1
                k += 1
            return u

        def lca(a: int, b: int) -> int:
            if depth[a] < depth[b]:
                a, b = b, a
            a = jump(a, depth[a] - depth[b])
            if a == b:
                return a
            for k in range(LOG - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a = up[k][a]
                    b = up[k][b]
            return parent[a]

        ans = []
        for u, v in queries:
            if u == v:
                ans.append(u)
                continue
            anc = lca(u, v)
            total = dist[u] + dist[v] - 2 * dist[anc]
            if (dist[u] - dist[anc]) * 2 >= total:
                cur = u
                for k in range(LOG - 1, -1, -1):
                    nxt = up[k][cur]
                    if nxt != -1 and depth[nxt] >= depth[anc] and (dist[u] - dist[nxt]) * 2 < total:
                        cur = nxt
                ans.append(parent[cur])
            else:
                cur = v
                for k in range(LOG - 1, -1, -1):
                    nxt = up[k][cur]
                    if (
                        nxt != -1
                        and depth[nxt] > depth[anc]
                        and (dist[u] + dist[nxt] - 2 * dist[anc]) * 2 >= total
                    ):
                        cur = nxt
                ans.append(cur)
        return ans
