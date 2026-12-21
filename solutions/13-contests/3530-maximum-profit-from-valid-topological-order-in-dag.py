"""
3530. Maximum Profit from Valid Topological Order in DAG
https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

Pattern: Merge free nodes into constrained orders, or subset DP
Time: O(c! * c * n) when c ≤ 9, else O(2^n * n)  Space: O(2^n)
Place DAG nodes in a topological order. Node i in position p
contributes score[i] * p. n ≤ 22.

EN:
Nodes that never appear in an edge can sit in any position. With no
edges, sort the scores and give larger scores later positions. Split
the rest into constrained nodes and free scores sorted ascending.
When at most 9 nodes are constrained, enumerate their topological
orders. For one order, dp[i][j] is the best profit after placing the
first i constrained nodes and the first j free scores; the next
position is i + j + 1, and the next item is either the next
constrained node or the next free score. When more nodes are
constrained, subset DP places any node whose predecessors are
already in the mask.

UZ:
Hech bir qirrada uchramaydigan tugun istalgan pozitsiyada turishi
mumkin. Qirra bo'lmasa, ballarni saralab, kattaroq ballarga
keyinroq pozitsiya beramiz. Qolganini cheklangan tugunlar va
o'sish tartibida saralangan erkin ballarga ajratamiz. Cheklangan
tugunlar 9 tadan ko'p bo'lmasa, ularning topologik tartiblarini
sanaymiz. Bitta tartib uchun dp[i][j] — birinchi i cheklangan
tugun va birinchi j erkin ball qo'yilgandan keyingi eng yaxshi
foyda; keyingi pozitsiya i + j + 1, keyingi element esa yoki
keyingi cheklangan tugun, yoki keyingi erkin ball. Cheklangan
tugunlar ko'proq bo'lsa, qismto'plam DP oldingilari allaqachon
maskada bo'lgan istalgan tugunni joylaydi.
"""

from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            ordered = sorted(score)
            return sum(v * (i + 1) for i, v in enumerate(ordered))

        incident = [False] * n
        pred = [0] * n
        for u, v in edges:
            incident[u] = True
            incident[v] = True
            pred[v] |= 1 << u
        constrained = [i for i in range(n) if incident[i]]
        free_scores = sorted(score[i] for i in range(n) if not incident[i])

        if len(constrained) <= 9:
            return self._by_orders(constrained, free_scores, edges, score)
        return self._by_mask(n, pred, score)

    def _by_orders(self, constrained, free_scores, edges, score):
        idx = {node: i for i, node in enumerate(constrained)}
        m = len(constrained)
        need = [0] * m
        for u, v in edges:
            if u in idx and v in idx:
                need[idx[v]] |= 1 << idx[u]
        best = 0
        order = []

        def merge(ord_nodes):
            k = len(free_scores)
            mm = len(ord_nodes)
            dp = [[-1] * (k + 1) for _ in range(mm + 1)]
            dp[0][0] = 0
            for i in range(mm + 1):
                row = dp[i]
                for j in range(k + 1):
                    cur = row[j]
                    if cur < 0:
                        continue
                    pos = i + j + 1
                    if i < mm:
                        nxt = cur + score[ord_nodes[i]] * pos
                        if nxt > dp[i + 1][j]:
                            dp[i + 1][j] = nxt
                    if j < k:
                        nxt = cur + free_scores[j] * pos
                        if nxt > dp[i][j + 1]:
                            dp[i][j + 1] = nxt
            return dp[mm][k]

        def dfs(used):
            nonlocal best
            if len(order) == m:
                best = max(best, merge([constrained[i] for i in order]))
                return
            for i in range(m):
                if used & (1 << i):
                    continue
                if need[i] & ~used:
                    continue
                order.append(i)
                dfs(used | (1 << i))
                order.pop()

        dfs(0)
        return best

    def _by_mask(self, n, pred, score):
        size = 1 << n
        dp = [-1] * size
        dp[0] = 0
        for mask in range(size):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if mask & bit:
                    continue
                if pred[i] & ~mask:
                    continue
                nxt = cur + score[i] * pos
                nmask = mask | bit
                if nxt > dp[nmask]:
                    dp[nmask] = nxt
        return dp[size - 1]
