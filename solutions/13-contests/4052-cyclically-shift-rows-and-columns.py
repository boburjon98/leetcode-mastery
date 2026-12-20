"""
4052. Cyclically Shift Rows and Columns
https://leetcode.com/problems/cyclically-shift-rows-and-columns/

Pattern: Shift every row left, then every column up
Time: O(n^2)  Space: O(n^2)
Cyclically shift row i left by rowShift[i], then shift column j up
by colShift[j]. Return the resulting grid. n ≤ 10.

EN:
Build an intermediate grid by moving each entry left by its row
shift, wrapping around the row. Then build the answer by moving each
entry of that grid up by its column shift, wrapping around the
column. The second pass uses the already shifted rows.

UZ:
Oraliq to'rni har bir elementni o'z qatori siljishi bo'yicha chapga,
qator bo'ylab aylanib, ko'chirish orqali quramiz. Keyin javobni shu
to'rning har bir elementini o'z ustuni siljishi bo'yicha yuqoriga,
ustun bo'ylab aylanib, ko'chirish orqali quramiz. Ikkinchi o'tish
allaqachon siljitilgan qatorlardan foydalanadi.
"""

from typing import List


class Solution:
    def cyclicShift(
        self,
        n: int,
        grid: List[List[int]],
        rowShift: List[int],
        colShift: List[int],
    ) -> List[List[int]]:
        after_rows = [[0] * n for _ in range(n)]
        for i in range(n):
            k = rowShift[i] % n
            for j in range(n):
                after_rows[i][(j - k) % n] = grid[i][j]
        out = [[0] * n for _ in range(n)]
        for j in range(n):
            k = colShift[j] % n
            for i in range(n):
                out[(i - k) % n][j] = after_rows[i][j]
        return out
