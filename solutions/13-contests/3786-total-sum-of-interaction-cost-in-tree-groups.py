"""
3786. Total Sum of Interaction Cost in Tree Groups
https://leetcode.com/problems/total-sum-of-interaction-cost-in-tree-groups/

Pattern: Tree DP / edge contribution
Time: O(n · G)  Space: O(n · G)
Sum path lengths over unordered same-group pairs. n ≤ 1e5, groups ≤ 20.

EN:
Each same-group path contributes 1 for every edge it crosses, so sum
distances by summing, over edges, how many same-group pairs the edge
separates. Root the tree at 0 and, for every node, count how many nodes
of each group sit in its subtree. The edge above a child subtree with c
nodes of a group is crossed by c · (total[group] − c) same-group pairs.
Add that product for every group and every non-root node. Groups are
labeled 1..20, so a fixed 21-slot counter per node is enough.

UZ:
Bir xil guruhdagi yo'l har kesib o'tgan qirra uchun 1 qo'shadi, shuning
uchun masofalar yig'indisini har qirra ajratadigan juftlar orqali
hisoblaymiz. Daraxtni 0 da ildizlab, har tugun ostidagi har guruh
sonini sanaymiz. Bolaning ostida c ta guruh tuguni bo'lsa, yuqoridagi
qirra c · (total − c) juft tomonidan kesiladi. Har guruh va ildizdan
boshqa har tugun uchun shu ko'paytmani qo'shamiz. Guruhlar 1..20,
shuning uchun har tugunga 21 katak yetadi.
"""

from typing import List


class Solution:
    def interactionCosts(
        self, n: int, edges: List[List[int]], group: List[int]
    ) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        total = [0] * 21
        for x in group:
            total[x] += 1

        parent = [-1] * n
        order = [0]
        for u in order:
            for v in g[u]:
                if v == parent[u]:
                    continue
                parent[v] = u
                order.append(v)

        cnt = [[0] * 21 for _ in range(n)]
        ans = 0
        for u in reversed(order):
            cnt[u][group[u]] += 1
            for v in g[u]:
                if parent[v] != u:
                    continue
                for lab in range(1, 21):
                    c = cnt[v][lab]
                    if c:
                        ans += c * (total[lab] - c)
                        cnt[u][lab] += c
        return ans
