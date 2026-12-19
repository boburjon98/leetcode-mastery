"""
4046. Minimum Cost Path With At Most K Turns
https://leetcode.com/problems/minimum-cost-path-with-at-most-k-turns/

Pattern: Dijkstra on (cell, direction, turns)
Time: O(m n k log(m n k))  Space: O(m n k)
Move four ways on a cost grid. A turn is a change of direction.
Reach the bottom-right with at most k turns, or return -1.

EN:
Cell costs are nonnegative and a cell may be revisited, so the cheapest
route is a shortest path whose state also remembers the incoming
direction and how many turns have been used. From (0, 0) the first step
in each legal direction costs the start cell plus the neighbor and uses
zero turns. Dijkstra then expands the cheapest state. Continuing in the
same direction keeps the turn count; changing direction adds one turn,
and a move that would exceed k is skipped. The first time the destination
is popped, its cost is optimal. A 1 by 1 grid returns the only cell.

UZ:
Katak narxlari manfiy emas va katak qayta tashrif etilishi mumkin,
shuning uchun eng arzon yo'l holati kelgan yo'nalish va burilishlar
sonini ham eslab qoladigan eng qisqa yo'ldir. (0, 0) dan har qonuniy
birinchi qadam bosh katak va qo'shni narxini qo'shadi va 0 burilish
ishlatadi. Dijkstra eng arzon holatni kengaytiradi. Bir xil yo'nalish
burilish sonini saqlaydi; yo'nalish o'zgarsa bitta burilish qo'shiladi
va k dan oshadigan yurish o'tkazib yuboriladi. Manzil birinchi marta
chiqarilganda narx optimal. 1 ga 1 katak yagona qiymatni qaytaradi.
"""

import heapq
from typing import List


class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        if m == 1 and n == 1:
            return grid[0][0]
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        INF = 10**18
        # dist[r][c][dir][turns]
        dist = [
            [[[INF] * (k + 1) for _ in range(4)] for _ in range(n)]
            for _ in range(m)
        ]
        pq = []
        for d, (dr, dc) in enumerate(dirs):
            nr, nc = dr, dc
            if 0 <= nr < m and 0 <= nc < n:
                cost = grid[0][0] + grid[nr][nc]
                dist[nr][nc][d][0] = cost
                heapq.heappush(pq, (cost, nr, nc, d, 0))
        while pq:
            cost, r, c, d, t = heapq.heappop(pq)
            if cost != dist[r][c][d][t]:
                continue
            if r == m - 1 and c == n - 1:
                return cost
            for nd, (dr, dc) in enumerate(dirs):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                nt = t + (0 if nd == d else 1)
                if nt > k:
                    continue
                ncost = cost + grid[nr][nc]
                if ncost < dist[nr][nc][nd][nt]:
                    dist[nr][nc][nd][nt] = ncost
                    heapq.heappush(pq, (ncost, nr, nc, nd, nt))
        return -1
