"""
4100. Minimum Cost Path With Even XOR Parity
https://leetcode.com/problems/minimum-cost-path-with-even-xor-parity/

Pattern: Tree DP (bottom-up on BFS order)
Time: O(n)  Space: O(n)

EN:
popcount(XOR of the path) is even iff the XOR of each node's bit-parity is 0 —
i.e. an even number of odd-parity nodes. Root the tree, then walk leaves→root.
For each node keep the cheapest downward chain for each parity (excluding the
node itself). When lifting a child through its parent edge, combine with earlier
sibling chains at the parent; update the global answer when the joined path has
even parity. No such path → -1.

UZ:
Yo'ldagi XOR ning popcount juftligi — har tugun bit-paritetining XOR i 0
bo'lishiga teng (toq paritetli tugunlar juft bo'lsin). Daraxtni ildizlab,
barglardan ildizga chiqamiz. Har tugunda (o'zini hisobga olmagan) har paritet
uchun eng arzon pastga zanjirni saqlaymiz. Bolani ota qirrasidan ko'targanda
oldingi aka-uka zanjirlari bilan birlashtiramiz; juft paritet chiqsa javobni
yangilaymiz. Yo'l yo'q bo'lsa → -1.
"""

from typing import List


class Solution:
    def minActivationCost(self, edges: List[List[int]], values: List[int]) -> int:
        n = len(values)
        par = [bin(v).count("1") & 1 for v in values]
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, c in edges:
            adj[u].append((v, c))
            adj[v].append((u, c))

        INF = float("inf")
        parent = [-1] * n
        pcost = [0] * n
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v, c in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    pcost[v] = c
                    order.append(v)

        # acc[v][x]: cheapest chain strictly below v with parity x
        acc = [[0, INF] for _ in range(n)]
        ans = INF
        for v in reversed(order):
            p = parent[v]
            if p < 0:
                break
            down = [INF, INF]
            for x in range(2):
                if acc[v][x] < INF:
                    down[par[v] ^ x] = acc[v][x]
            w = pcost[v]
            ap = acc[p]
            for q in range(2):
                if down[q] == INF:
                    continue
                cost = down[q] + w
                for x in range(2):
                    if ap[x] < INF and (par[p] ^ x ^ q) == 0:
                        ans = min(ans, ap[x] + cost)
                ap[q] = min(ap[q], cost)

        return -1 if ans == INF else int(ans)
