"""
3367. Maximize Sum of Weights after Edge Removals
https://leetcode.com/problems/maximize-sum-of-weights-after-edge-removals/

Pattern: Tree DP that keeps the best degree-limited child edges
Time: O(n log n)  Space: O(n)
Remove edges so every node has degree at most k, and maximize
the sum of remaining edge weights. n ≤ 1e5.

EN:
Root the tree and compute two values for every subtree. The free
value is the best remaining weight when the node may still use k
edges. The restricted value is the best weight when one edge is
already used by the parent, so only k - 1 child edges remain.
For each child, the gain of keeping that edge is the child
weight plus the child's restricted value minus the child's free
value. Add the positive gains of the best k children for the
free value, and the best k - 1 children for the restricted value.
The root has no parent, so the answer is its free value.

UZ:
Daraxtni ildizlaymiz va har bir qism daraxt uchun ikki qiymat
hisoblaymiz. Erkin qiymat tugun hali k ta qirra ishlata olganda
eng yaxshi qolgan og'irlik. Cheklangan qiymat ota qirrasi
allaqachon ishlatilganda, faqat k - 1 ta bola qirrasi qolganda
eng yaxshi og'irlik. Har bir bola uchun shu qirrani saqlash
foydasi bola og'irligi plus bolaning cheklangan qiymati minus
bolaning erkin qiymati. Erkin qiymat uchun eng yaxshi k ta
bolaning musbat foydalarini, cheklangan qiymat uchun eng yaxshi
k - 1 ta bolanikini qo'shamiz. Ildizning otasi yo'q, shuning
uchun javob uning erkin qiymati.
"""

from typing import List
import sys

class Solution:
    def maximizeSumOfWeights(self, edges: List[List[int]], k: int) -> int:
        n = len(edges) + 1
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))
        sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 10))

        def dfs(u: int, parent: int):
            base = 0
            gains = []
            for v, w in g[u]:
                if v == parent:
                    continue
                free_v, rest_v = dfs(v, u)
                base += free_v
                gains.append(w + rest_v - free_v)
            gains.sort(reverse=True)
            free = base + sum(gain for gain in gains[:k] if gain > 0)
            rest = base + sum(gain for gain in gains[: max(k - 1, 0)] if gain > 0)
            return free, rest

        return dfs(0, -1)[0]
