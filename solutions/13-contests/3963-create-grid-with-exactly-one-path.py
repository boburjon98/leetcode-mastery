"""
3963. Create Grid With Exactly One Path
https://leetcode.com/problems/create-grid-with-exactly-one-path/

Pattern: One monotone corridor along the top and right border
Time: O(m * n)  Space: O(m * n)
Build an m by n grid of '.' and '#' with exactly one path from
the top-left cell to the bottom-right cell, moving only right or
down. 1 ≤ m, n ≤ 25.

EN:
Fill the grid with obstacles. Open every cell of the first row
and every cell of the last column. From the start, the only free
moves stay on that corridor until the end, so exactly one path
exists. A single row or column is already one open corridor.

UZ:
To'rni to'siqlar bilan to'ldiramiz. Birinchi qatorning va oxirgi
ustunning har bir katakchasini ochamiz. Boshlanishdan yagona
bo'sh yurishlar oxirigacha shu yo'lakda qoladi, shuning uchun
aynan bitta yo'l bor. Bitta qator yoki ustun allaqachon bitta
ochiq yo'lak.
"""

from typing import List


class Solution:
    def createGrid(self, m: int, n: int) -> List[str]:
        grid = [['#'] * n for _ in range(m)]
        for j in range(n):
            grid[0][j] = '.'
        for i in range(m):
            grid[i][n - 1] = '.'
        return [''.join(row) for row in grid]
