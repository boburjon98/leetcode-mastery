"""
3643. Flip Square Submatrix Vertically
https://leetcode.com/problems/flip-square-submatrix-vertically/

Pattern: Reverse the rows of a k by k block
Time: O(k^2)  Space: O(1)
Flip the square submatrix whose top-left corner is (x, y) by
reversing its rows vertically. m, n ≤ 50.

EN:
Walk the top half of the square. For each row offset, swap
that row of the block with the matching row from the bottom,
exchanging only the k columns that belong to the square.
Return the same grid after the swaps.

UZ:
Kvadratning yuqori yarmini ko'rib chiqamiz. Har bir qator
siljishi uchun blokning shu qatorini pastdagi mos qator bilan
almashtiramiz va faqat kvadratga tegishli k ta ustunni
almashtiramiz. Almashuvlardan keyin shu panjarani qaytaramiz.
"""

from typing import List


class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        for i in range(k // 2):
            r1 = x + i
            r2 = x + k - 1 - i
            for j in range(k):
                grid[r1][y + j], grid[r2][y + j] = grid[r2][y + j], grid[r1][y + j]
        return grid
