"""
4084. Last Visited Cell in a Directional Grid
https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/

Pattern: Simulate the walk until the next cell is outside or already seen
Time: O(m * n)  Space: O(m * n)
Start at (0, 0) and follow L, R, U, D. Stop before leaving the
grid or re-entering a visited cell. Return the last visited
cell. m * n ≤ 1e5.

EN:
Begin at the top-left cell and mark each visited cell. From
the current cell, read its direction and look at the neighbor
it points to. If that neighbor is outside the grid or already
visited, the walk ends and the current cell is the answer.
Otherwise move there and repeat.

UZ:
Yuqori chap katakdan boshlab har bir tashrif buyurilgan
katakni belgilaymiz. Joriy katakdan uning yo'nalishini o'qib,
ko'rsatgan qo'shnisiga qaraymiz. Agar bu qo'shni panjara
tashqarisida yoki allaqachon tashrif buyurilgan bo'lsa, yurish
tugaydi va joriy katak javob bo'ladi. Aks holda u yerga o'tib,
takrorlaymiz.
"""


class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        move = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
        seen = set()
        r = c = 0
        while True:
            seen.add((r, c))
            dr, dc = move[grid[r][c]]
            nr, nc = r + dr, c + dc
            if not (0 <= nr < m and 0 <= nc < n) or (nr, nc) in seen:
                return [r, c]
            r, c = nr, nc
