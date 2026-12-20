"""
3544. Subtree Inversion Sum
https://leetcode.com/problems/subtree-inversion-sum/

Pattern: Tree DP on inversion parity and distance to the last inversion
Time: O(n * k)  Space: O(n * k)
Invert a node only when every inverted ancestor is at least k edges
away. An inversion flips the whole subtree. n ≤ 5e4, k ≤ 50.

EN:
Root the tree and process nodes from the leaves upward. For each
node, the state is the parity of inverted ancestors and the distance
to the nearest inverted ancestor, capped at k. Leaving the node
unchanged keeps that parity and increases the distance by one.
Inverting is allowed only when the distance is already k; it flips
the parity for the subtree and resets the child distance to 1. The
better of those two choices is stored, and the root answer uses
parity 0 and distance k.

UZ:
Daraxtni ildizlaymiz va tugunlarni barglardan yuqoriga qarab
qayta ishlaymiz. Har bir tugun holati inversiya qilingan ajdodlar
juftligi va eng yaqin inversiya qilingan ajdodgacha bo'lgan,
k bilan cheklangan masofadir. Tugunni o'zgartirmaslik juftlikni
saqlaydi va masofani birga oshiradi. Inversiya faqat masofa
allaqachon k bo'lganda mumkin; u qism daraxt juftligini
ag'daradi va bola masofasini 1 ga qaytaradi. Shu ikki tanlovning
yaxshirog'i saqlanadi, ildiz javobi esa juftlik 0 va masofa k
dan olinadi.
"""

from typing import List


class Solution:
    def subtreeInversionSum(self, edges: List[List[int]], nums: List[int], k: int) -> int:
        n = len(nums)
        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        parent = [-1] * n
        order = [0]
        parent[0] = 0
        for u in order:
            for v in g[u]:
                if parent[v] == -1:
                    parent[v] = u
                    order.append(v)

        # dp[u][p][d]: max subtree sum
        # p = parity of inverted strict ancestors, d = min(k, dist to nearest inverted ancestor)
        dp = [[[0] * (k + 1) for _ in range(2)] for _ in range(n)]
        for u in reversed(order):
            children = [v for v in g[u] if parent[v] == u]
            for p in range(2):
                for d in range(k + 1):
                    # do not invert u
                    val = nums[u] if p == 0 else -nums[u]
                    nd = d + 1 if d < k else k
                    total = val
                    for v in children:
                        total += dp[v][p][nd]
                    best = total
                    if d >= k:
                        val2 = -nums[u] if p == 0 else nums[u]
                        total2 = val2
                        for v in children:
                            total2 += dp[v][p ^ 1][1 if k >= 1 else 0]
                        if total2 > best:
                            best = total2
                    dp[u][p][d] = best
        return dp[0][0][k]
