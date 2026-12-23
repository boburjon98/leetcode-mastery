"""
3812. Minimum Edge Toggles on a Tree
https://leetcode.com/problems/minimum-edge-toggles-on-a-tree/

Pattern: Postorder tree DP that fixes each child through its parent edge
Time: O(n)  Space: O(n)
Toggle both endpoints of chosen edges so start becomes target.
Return the chosen edge indices in increasing order, or [-1] if
impossible. 2 ≤ n ≤ 1e5. Each edge is used at most once in a
minimum solution, because toggling it twice cancels out.

EN:
Build the adjacency list and mark every node whose color must
change. Root the tree at node 0 and record each node's parent.
Walk the nodes from the leaves upward. After a node's subtree
has been processed, the only unused edge that can still flip
that node is the edge to its parent. If the node still needs a
flip, toggle that parent edge and also flip the parent. The root
has no parent edge, so if the root still needs a flip at the end,
the transformation is impossible. Otherwise sort the toggled
edge indices.

UZ:
Qo'shnilar ro'yxatini quramiz va rangi o'zgarishi kerak bo'lgan
har bir tugunni belgilaymiz. Daraxtni 0-tugunda ildizlaymiz va
har tugunning otasini yozamiz. Tugunlarni barglardan yuqoriga
qarab ko'rib chiqamiz. Tugun qismdaraxti ishlangach, shu tugunni
hali ham ag'dara oladigan yagona ishlatilmagan qirra uning ota
qirrasidir. Tugun hali ham ag'darilishi kerak bo'lsa, ota
qirrasini ag'daramiz va otani ham ag'daramiz. Ildizning ota
qirrasi yo'q, shuning uchun oxirida ildiz hali ham ag'darilishi
kerak bo'lsa, o'zgartirish mumkin emas. Aks holda ag'darilgan
qirra indekslarini tartiblaymiz.
"""

from typing import List


class Solution:
    def minimumFlips(
        self, n: int, edges: List[List[int]], start: str, target: str
    ) -> List[int]:
        g = [[] for _ in range(n)]
        for i, (a, b) in enumerate(edges):
            g[a].append((b, i))
            g[b].append((a, i))
        need = [start[i] != target[i] for i in range(n)]
        parent = [-1] * n
        pedge = [-1] * n
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v, ei in g[u]:
                if seen[v]:
                    continue
                seen[v] = True
                parent[v] = u
                pedge[v] = ei
                order.append(v)
        flips = []
        for u in reversed(order):
            if u == 0:
                continue
            if need[u]:
                flips.append(pedge[u])
                need[u] = False
                need[parent[u]] = not need[parent[u]]
        if need[0]:
            return [-1]
        flips.sort()
        return flips
