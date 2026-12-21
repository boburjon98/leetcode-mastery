"""
4003. Minimum Cost Path with Alternating Directions III
https://leetcode.com/problems/minimum-cost-path-with-alternating-directions-iii/

Pattern: Dijkstra on cell and next-action parity
Time: O(mn log(mn))  Space: O(mn)
Reach the bottom-right cell of an m by n grid. Entering (i, j)
costs (i+1)*(j+1). Odd actions prefer right or down, even actions
prefer left or up. A wait or a wrong-direction move pays
penalty[i][j]. m*n ≤ 1e5.

EN:
Start at (0, 0) after paying its entrance cost, with the next
action odd. Each state stores the cell and whether the next
action number is odd. From a state, wait in place and pay the
cell penalty, or move to a neighbor. A move always pays the
destination entrance cost, and also the current penalty when the
direction does not match the required parity. After every action
the parity flips. Dijkstra returns the cheapest way to reach the
target.

UZ:
(0, 0) katagiga uning kirish narxini to'lab kiramiz va keyingi
amal toq bo'ladi. Har bir holat katakni va keyingi amal raqami
toqligini saqlaydi. Holatdan joyida kutib, katak jarimasini
to'lash yoki qo'shni katakka yurish mumkin. Yurish har doim
manzilning kirish narxini to'laydi va yo'nalish kerakli
juftlikka mos kelmasa, joriy jarimani ham to'laydi. Har bir
amaldan keyin juftlik almashadi. Dijkstra nishonga eng arzon
yo'lni qaytaradi.
"""

from typing import List


class Solution:
    def minCost(self, m: int, n: int, penalty: List[List[int]]) -> int:
        import heapq

        def enter(i, j):
            return (i + 1) * (j + 1)

        inf = 10**30
        # dist[i][j][p]: p is 1 when the next action number is odd
        dist = [[[inf, inf] for _ in range(n)] for _ in range(m)]
        start = enter(0, 0)
        dist[0][0][1] = start
        pq = [(start, 0, 0, 1)]
        moves = ((0, 1, "R"), (1, 0, "D"), (0, -1, "L"), (-1, 0, "U"))
        while pq:
            cost, i, j, p = heapq.heappop(pq)
            if cost != dist[i][j][p]:
                continue
            if i == m - 1 and j == n - 1:
                return cost
            wait_cost = cost + penalty[i][j]
            np = 1 - p
            if wait_cost < dist[i][j][np]:
                dist[i][j][np] = wait_cost
                heapq.heappush(pq, (wait_cost, i, j, np))
            for di, dj, d in moves:
                ni, nj = i + di, j + dj
                if ni < 0 or ni >= m or nj < 0 or nj >= n:
                    continue
                if p == 1:
                    violate = d not in "RD"
                else:
                    violate = d not in "LU"
                nc = cost + enter(ni, nj) + (penalty[i][j] if violate else 0)
                if nc < dist[ni][nj][np]:
                    dist[ni][nj][np] = nc
                    heapq.heappush(pq, (nc, ni, nj, np))
        return min(dist[m - 1][n - 1])
