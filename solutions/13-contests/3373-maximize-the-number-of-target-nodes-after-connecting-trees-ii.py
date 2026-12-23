"""
3373. Maximize the Number of Target Nodes After Connecting Trees II
https://leetcode.com/problems/maximize-the-number-of-target-nodes-after-connecting-trees-ii/

Pattern: Bipartite colors; even distance stays inside one color
Time: O(n + m)  Space: O(n + m)
A node is target to another when their path has even length.
For each node of the first tree, add one edge between the trees
and maximize how many nodes are target to that node. n, m ≤ 1e5.

EN:
Color both trees so that neighbors have opposite colors. Inside
the first tree, the targets of node i are exactly the nodes with
the same color as i, because the added edge does not create a
new path between first-tree nodes. The second tree has at least
two nodes, so both colors appear. Whatever node of the first
tree is chosen as the attachment, the second-tree endpoint can
be chosen so that the larger color class of the second tree is
exactly the set of second-tree nodes at even distance from i.
The answer for i is therefore its same-color count plus that
larger second-tree class.

UZ:
Ikkala daraxtni qo'shnilar qarama-qarshi rangda bo'ladigan qilib
bo'yaymiz. Birinchi daraxtda i tugunning nishonlari aynan i bilan
bir xil rangdagi tugunlar, chunki qo'shilgan qirra birinchi
daraxt tugunlari orasida yangi yo'l yaratmaydi. Ikkinchi daraxtda
kamida ikkita tugun bor, shuning uchun ikkala rang ham uchraydi.
Birinchi daraxtdan qaysi tugun ulansa ham, ikkinchi daraxt uchini
shunday tanlash mumkinki, ikkinchi daraxtning kattaroq rang
sinfi i dan juft masofadagi ikkinchi daraxt tugunlariga teng
bo'ladi. Shuning uchun i uchun javob uning bir xil rang soni
plus shu kattaroq ikkinchi daraxt sinfi.
"""

from typing import List

class Solution:
    def maxTargetNodes(self, edges1: List[List[int]], edges2: List[List[int]]) -> List[int]:
        def colors(n, edges):
            g = [[] for _ in range(n)]
            for a, b in edges:
                g[a].append(b)
                g[b].append(a)
            col = [-1] * n
            for start in range(n):
                if col[start] != -1:
                    continue
                col[start] = 0
                stack = [start]
                while stack:
                    u = stack.pop()
                    for v in g[u]:
                        if col[v] == -1:
                            col[v] = col[u] ^ 1
                            stack.append(v)
            return col

        n = len(edges1) + 1
        m = len(edges2) + 1
        col1 = colors(n, edges1)
        col2 = colors(m, edges2)
        count1 = [col1.count(0), col1.count(1)]
        best2 = max(col2.count(0), col2.count(1))
        return [count1[col1[i]] + best2 for i in range(n)]
