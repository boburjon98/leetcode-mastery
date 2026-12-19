"""
3651. Minimum Cost Path with Teleportations
https://leetcode.com/problems/minimum-cost-path-with-teleportations/

Pattern: Layered right/down DP with value-ordered teleports
Time: O(k * m * n + m * n * log(m * n))  Space: O(m * n)
A normal move pays the destination cell. A teleport costs 0 and may
land on any cell whose value is at most the current cell, at most k
times. Grid sides are at most 80 and k is at most 10.

EN:
Sort the cells by value and keep the cheapest cost of reaching each
cell after the allowed right and down moves. The start cell costs 0.
For each teleport, scan cells from high value to low value and keep
the cheapest cost among sources already seen, whose values are at
least the destination value. Every cell of the current value can be
reached by teleport for that source cost. Costs already achieved
without this teleport stay available. A right/down sweep then lets
the path continue. After k teleport layers, the destination cost is
the answer.

UZ:
Kataklarni qiymat bo'yicha saralaymiz va har bir katakka o'ngga va
pastga yurishlardan keyin eng arzon yetib borish narxini saqlaymiz.
Boshlang'ich katak narxi 0. Har bir teleport uchun kataklarni yuqori
qiymatdan pastga ko'ramiz va allaqachon ko'rilgan, qiymati manzil
qiymatidan kam bo'lmagan manbalar orasidagi eng arzon narxni
saqlaymiz. Joriy qiymatdagi har bir katakka shu manba narxi bilan
teleport qilish mumkin. Bu teleportsiz erishilgan narxlar ham
qoladi. Keyin o'ngga va pastga yurish yo'lni davom ettiradi. k ta
teleport qatlamidan keyin manzil narxi javobdir.
"""


class Solution:
    def minCost(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        cells = [(grid[i][j], i, j) for i in range(m) for j in range(n)]
        cells.sort()
        INF = 10**18

        def normal(seed):
            dp = [row[:] for row in seed]
            for i in range(m):
                for j in range(n):
                    best = dp[i][j]
                    if i:
                        best = min(best, dp[i - 1][j] + grid[i][j])
                    if j:
                        best = min(best, dp[i][j - 1] + grid[i][j])
                    dp[i][j] = best
            # start cell cost stays 0 only if seed start is 0 and we never add grid[0][0]
            dp[0][0] = min(dp[0][0], seed[0][0])
            return dp

        seed = [[INF] * n for _ in range(m)]
        seed[0][0] = 0
        cur = normal(seed)
        for _ in range(k):
            # teleport from cells reachable with current cost; dest value <= source value
            tele = [[INF] * n for _ in range(m)]
            best = INF
            p = len(cells) - 1
            # process destination values from high to low; sources with value >= dest
            idx = len(cells) - 1
            # group by value
            while idx >= 0:
                val = cells[idx][0]
                j = idx
                while j >= 0 and cells[j][0] == val:
                    _, x, y = cells[j]
                    if cur[x][y] < best:
                        best = cur[x][y]
                    j -= 1
                for t in range(j + 1, idx + 1):
                    _, x, y = cells[t]
                    tele[x][y] = best
                idx = j
            for i in range(m):
                for j in range(n):
                    tele[i][j] = min(tele[i][j], cur[i][j])
            cur = normal(tele)
        return cur[m - 1][n - 1]
