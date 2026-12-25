"""
3772. Maximum Subgraph Score in a Tree
https://leetcode.com/problems/maximum-subgraph-score-in-a-tree/

Pattern: Subtree gains, then reroot the best connected score
Time: O(n)  Space: O(n)
For every node, return the maximum score of a connected
subgraph that contains it. Score is good nodes minus bad
nodes. n ≤ 1e5.

EN:
Give every good node value 1 and every bad node value -1.
Root the tree and, from the leaves upward, compute the
best score of a connected subgraph that stays inside a
node's subtree and contains that node: take the node, and
attach a child subtree only when that child's best score
is positive. Then walk back down. The best score for a
node is its subtree score plus the parent-side score, but
only if the parent side is positive. The parent-side score
of a child is the parent's full answer minus the positive
part of that child's subtree score, because the rest of
the tree is exactly the parent together with every other
direction.

UZ:
Har bir yaxshi tugunga 1, yomon tugunga -1 qiymat beramiz.
Daraxtni ildizlaymiz va barglardan yuqoriga qarab, tugun
qismdaraxti ichida qoladigan va shu tugunni o'z ichiga
oladigan bog'langan qismgrafning eng yaxshi ballini
hisoblaymiz: tugunni olamiz va bola qismdaraxtini faqat
uning eng yaxshi balli musbat bo'lsa ulaymiz. Keyin pastga
qaytamiz. Tugunning eng yaxshi balli uning qismdaraxt
balli va ota tomon balli, lekin ota tomoni musbat
bo'lsagina. Bolaning ota tomon balli otaning to'liq
javobidan shu bolaning qismdaraxt ballining musbat
qismini ayirishdir, chunki daraxtning qolgani aynan ota
va boshqa har bir yo'nalishdir.
"""

from typing import List


class Solution:
    def maxSubgraphScore(
        self, n: int, edges: List[List[int]], good: List[int]
    ) -> List[int]:
        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        val = [1 if x else -1 for x in good]
        parent = [-1] * n
        order = [0]
        for u in order:
            for v in g[u]:
                if parent[v] == -1 and v != 0:
                    parent[v] = u
                    order.append(v)
        down = [0] * n
        for u in reversed(order):
            down[u] = val[u]
            for v in g[u]:
                if parent[v] == u and down[v] > 0:
                    down[u] += down[v]
        ans = [0] * n
        ans[0] = down[0]
        for u in order:
            for v in g[u]:
                if parent[v] == u:
                    up = ans[u] - max(0, down[v])
                    ans[v] = down[v] + max(0, up)
        return ans
