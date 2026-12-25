"""
3648. Minimum Sensors to Cover Grid
https://leetcode.com/problems/minimum-sensors-to-cover-grid/

Pattern: Tile the grid with squares of side 2k+1
Time: O(1)  Space: O(1)
A sensor covers every cell within Chebyshev distance k.
Return the minimum sensors that cover an n by m grid.
n, m, k ≤ 1000.

EN:
A sensor covers a square of side 2k+1, clipped by the grid
border. Those squares can be placed on a regular lattice
without leaving a gap, and no sensor covers more rows or
columns than that side. The minimum count is therefore the
number of such squares needed along the rows times the
number needed along the columns.

UZ:
Sensor tomoni 2k+1 bo'lgan kvadratni qoplaydi, chegara
to'r bilan kesiladi. Shu kvadratlarni bo'sh joy qoldirmasdan
muntazam panjaraga qo'yish mumkin, va hech bir sensor shu
tomondan ko'proq qator yoki ustunni qoplamaydi. Shuning
uchun minimal son qatorlar bo'ylab kerakli shunday kvadratlar
sonining ustunlar bo'ylab kerakli songa ko'paytmasidir.
"""


class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        side = 2 * k + 1
        return ((n + side - 1) // side) * ((m + side - 1) // side)
