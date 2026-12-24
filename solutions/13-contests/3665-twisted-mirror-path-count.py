"""
3665. Twisted Mirror Path Count
https://leetcode.com/problems/twisted-mirror-path-count/

Pattern: Land after mirror reflections, then add path counts forward
Time: O(mn * (m + n))  Space: O(mn)
A robot walks from the top-left cell to the bottom-right cell,
only right or down. A mirror turns a rightward entry downward
and a downward entry rightward. Count the valid paths modulo
1e9+7. m, n ≤ 500.

EN:
The robot never steps onto a mirror. A chosen move may hit a
mirror and keep reflecting until it lands on an empty cell or
leaves the grid. The helper follows that reflection chain from
the first cell the move tries to enter. Path counts are then
pushed from each empty cell that has already been reached: the
ways standing there are added to the empty cell where a right
move lands, and to the empty cell where a down move lands.
The destination count is the answer.

UZ:
Robot hech qachon oynaga qadam qo'ymaydi. Tanlangan yurish
oynaga urilishi va bo'sh katakka tushguncha yoki panjaradan
chiqib ketguncha aks etishda davom etishi mumkin. Yordamchi
funksiya yurish kirmoqchi bo'lgan birinchi katakdan shu aks
zanjirini kuzatadi. Keyin yo'l sonlari allaqachon yetib
borilgan har bir bo'sh katakdan oldinga suriladi: u yerda
turgan yo'llar o'ngga yurish tushadigan bo'sh katakka va
pastga yurish tushadigan bo'sh katakka qo'shiladi. Manzil
katagidagi son javobdir.
"""


from typing import List


class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])

        def land(r, c, dr, dc):
            while 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                if dr == 0:
                    r, c, dr, dc = r + 1, c, 1, 0
                else:
                    r, c, dr, dc = r, c + 1, 0, 1
            if 0 <= r < m and 0 <= c < n:
                return r, c
            return None

        ways = [[0] * n for _ in range(m)]
        ways[0][0] = 1
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1 or ways[r][c] == 0:
                    continue
                right = land(r, c + 1, 0, 1)
                if right is not None:
                    nr, nc = right
                    ways[nr][nc] = (ways[nr][nc] + ways[r][c]) % MOD
                down = land(r + 1, c, 1, 0)
                if down is not None:
                    nr, nc = down
                    ways[nr][nc] = (ways[nr][nc] + ways[r][c]) % MOD
        return ways[m - 1][n - 1]
