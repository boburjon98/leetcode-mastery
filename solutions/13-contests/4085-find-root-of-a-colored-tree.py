"""
4085. Find Root of a Colored Tree
https://leetcode.com/problems/find-root-of-a-colored-tree/

Pattern: Orient edges by color cycle
Time: O(n)  Space: O(n)
Cycle R→B→W→R; each undirected edge gets one parent→child direction.

EN:
    NEXT maps parent color to required child color. Orient each edge
    along the cycle (or return -1 if colors are equal / not adjacent).
    Track indeg/outdeg. Valid root: unique indegree-0 node, every outdeg
    ≤ 2 (binary children).

UZ:
NEXT ota rangini farzand rangiga bog'laydi. Har bir qirra sikl bo'yicha
yo'naltiriladi (teng/yondosh bo'lmasa -1). indeg/outdeg saqlaymiz.
Yaroqli ildiz: yagona indeg=0, barcha outdeg ≤ 2.
"""

from typing import List


class Solution:
    def findColoredRoot(self, edges: List[List[int]], colors: str) -> int:
        NEXT = {"R": "B", "B": "W", "W": "R"}
        n = len(colors)
        indeg = [0] * n
        outdeg = [0] * n
        for u, v in edges:
            cu, cv = colors[u], colors[v]
            if cv == NEXT[cu]:
                outdeg[u] += 1
                indeg[v] += 1
            elif cu == NEXT[cv]:
                outdeg[v] += 1
                indeg[u] += 1
            else:
                return -1
        roots = [i for i in range(n) if indeg[i] == 0]
        if len(roots) != 1:
            return -1
        if any(d > 2 for d in outdeg):
            return -1
        return roots[0]
