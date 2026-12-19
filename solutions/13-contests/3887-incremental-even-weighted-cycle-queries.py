"""
3887. Incremental Even-Weighted Cycle Queries
https://leetcode.com/problems/incremental-even-weighted-cycle-queries/

Pattern: Union-find with parity
Time: O((n + m) α(n))  Space: O(n)
Add each 0/1 edge only when every cycle in the graph still has even
weight. n, m ≤ 5e4, so the edges must be processed online.

EN:
Every cycle has even weight exactly when each node can be given a
parity and every edge weight equals the xor of its endpoints. A
union-find stores that parity relative to each parent. find compresses
the path and folds the parent parity into the node. If the two ends
are already in one component, the edge is kept only when their stored
parities xor to the edge weight. Otherwise the edge joins the
components, and the root parity is chosen so the new relation holds.
Count every edge that is kept.

UZ:
Har siklning og'irligi juft bo'lishi har tugunga juftlik berib, har
qirra og'irligi uchlari xor iga teng bo'lganda mumkin. Union-find shu
juftlikni har ota nisbatan saqlaydi. find yo'lni siqadi va ota
juftligini tugunga qo'shadi. Ikki uch allaqachon bitta komponentda
bo'lsa, qirra faqat saqlangan juftliklar xori qirra og'irligiga teng
bo'lsa qoladi. Aks holda qirra komponentlarni birlashtiradi va ildiz
juftligi yangi munosabat saqlanadigan qilib tanlanadi. Qolgan har
qirrani sanaymiz.
"""


class Solution:
    def numberOfEdgesAdded(self, n: int, edges: list[list[int]]) -> int:
        parent = list(range(n))
        rank = [0] * n
        parity = [0] * n  # parity of node relative to parent

        def find(x):
            if parent[x] != x:
                p = parent[x]
                parent[x] = find(p)
                parity[x] ^= parity[p]
            return parent[x]

        added = 0
        for u, v, w in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                # attach ru under rv; parity[u] xor parity[v] should equal w
                # after union, parity[ru] chosen so that relation holds
                # parity[u] ^ parity[ru_new] ...
                # We want (par[u] xor par[v]) == w after union.
                # Currently par[u] is parity to ru, par[v] to rv.
                # Set par[ru] = par[u] xor par[v] xor w, parent[ru]=rv
                parent[ru] = rv
                parity[ru] = parity[u] ^ parity[v] ^ w
                added += 1
            else:
                if (parity[u] ^ parity[v]) == w:
                    added += 1
        return added
