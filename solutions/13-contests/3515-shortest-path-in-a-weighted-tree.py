"""
3515. Shortest Path in a Weighted Tree
https://leetcode.com/problems/shortest-path-in-a-weighted-tree/

Pattern: Euler tour plus a Fenwick tree of edge-weight deltas
Time: O((n + q) log n)  Space: O(n)
A tree is rooted at 1. Queries either change an edge weight or
ask for the distance from the root to a node. n, q ≤ 1e5.

EN:
Run a depth-first search from node 1. Store each node's parent,
the weight of the edge to that parent, the original root
distance, and the entry and exit times of its subtree. A
Fenwick tree starts at zero and records later weight changes.
When an edge changes, add the difference to every entry time in
the child subtree. The current distance to a node is its
original distance plus the Fenwick value at its entry time.

UZ:
1-tugundan chuqurlik bo'yicha qidiruv yuritamiz. Har bir
tugunning ota-onasini, ota-onaga boruvchi qirra og'irligini,
dastlabki ildiz masofasini va qismdaraxtning kirish hamda
chiqish vaqtlarini saqlaymiz. Fenwick daraxti noldan boshlanadi
va keyingi og'irlik o'zgarishlarini yozadi. Qirra o'zgarganda,
farqni bola qismdaraxtidagi har bir kirish vaqtiga qo'shamiz.
Tugungacha joriy masofa uning dastlabki masofasi plus kirish
vaqtidagi Fenwick qiymatidir.
"""

from typing import List


class Solution:
    def treeQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        g = [[] for _ in range(n + 1)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        parent = [0] * (n + 1)
        weight = [0] * (n + 1)
        dist = [0] * (n + 1)
        tin = [0] * (n + 1)
        tout = [0] * (n + 1)
        timer = 0
        stack = [(1, 0, 0)]
        order = []
        while stack:
            u, p, state = stack.pop()
            if state == 0:
                parent[u] = p
                timer += 1
                tin[u] = timer
                stack.append((u, p, 1))
                for v, w in g[u]:
                    if v == p:
                        continue
                    weight[v] = w
                    dist[v] = dist[u] + w
                    stack.append((v, u, 0))
            else:
                tout[u] = timer

        bit = [0] * (n + 2)

        def add(i, val):
            while i <= n:
                bit[i] += val
                i += i & -i

        def range_add(l, r, val):
            add(l, val)
            add(r + 1, -val)

        def point(i):
            res = 0
            while i > 0:
                res += bit[i]
                i -= i & -i
            return res

        ans = []
        for q in queries:
            if q[0] == 1:
                _, u, v, w = q
                child = u if parent[u] == v else v
                delta = w - weight[child]
                weight[child] = w
                range_add(tin[child], tout[child], delta)
            else:
                ans.append(dist[q[1]] + point(tin[q[1]]))
        return ans
