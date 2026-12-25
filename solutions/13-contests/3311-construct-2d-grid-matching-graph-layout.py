"""
3311. Construct 2D Grid Matching Graph Layout
https://leetcode.com/problems/construct-2d-grid-matching-graph-layout/

Pattern: Walk one grid border, then fill each next row downward
Time: O(n)  Space: O(n)
Place nodes 0..n-1 so that grid neighbors are exactly the graph
edges. n ≤ 5e4. Any valid layout is accepted.

EN:
Build the adjacency lists. A one-row grid is a path: start at a
degree-1 node and always step to the unused neighbor. Otherwise
start at a corner of degree 2 and walk one border. From the
current border node, the next border node is the neighbor,
other than the previous node, that shares the fewest common
neighbors with that previous node. Stop when the walk reaches
the opposite corner. That walk is the first row. Every later
cell is the unique unused neighbor of the cell above it.

UZ:
Qo'shnilik ro'yxatlarini quramiz. Bir qatorli panjara yo'l:
darajasi 1 bo'lgan tugundan boshlab doim ishlatilmagan
qo'shniga o'tamiz. Aks holda darajasi 2 bo'lgan burchakdan
boshlab bitta chegarani yuramiz. Joriy chegara tugunidan
keyingi chegara tuguni oldingi tugundan boshqa, shu oldingi
tugun bilan eng kam umumiy qo'shnisi bor qo'shni. Yurish
qarama-qarshi burchakka yetganda to'xtaydi. Shu yurish birinchi
qator. Keyingi har bir katak ustidagi katakning yagona
ishlatilmagan qo'shnisi.
"""

from typing import List


class Solution:
    def constructGridLayout(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        deg = [len(nei) for nei in adj]
        start = min(range(n), key=lambda i: deg[i])
        if deg[start] == 1:
            row = [start]
            prev = -1
            cur = start
            while True:
                nxt = -1
                for nei in adj[cur]:
                    if nei != prev:
                        nxt = nei
                        break
                if nxt < 0:
                    break
                row.append(nxt)
                prev, cur = cur, nxt
            return [row]

        first = adj[start][0]
        border = [start, first]
        prev, cur = start, first
        while deg[cur] != 2:
            best = -1
            best_common = 5
            prev_set = set(adj[prev])
            for nei in adj[cur]:
                if nei == prev:
                    continue
                common = sum(1 for x in adj[nei] if x in prev_set)
                if common < best_common:
                    best_common = common
                    best = nei
            border.append(best)
            prev, cur = cur, best

        grid = [border]
        used = set(border)
        while len(used) < n:
            prev_row = grid[-1]
            row = []
            for node in prev_row:
                down = -1
                for nei in adj[node]:
                    if nei not in used:
                        down = nei
                        break
                row.append(down)
                used.add(down)
            grid.append(row)
        return grid
