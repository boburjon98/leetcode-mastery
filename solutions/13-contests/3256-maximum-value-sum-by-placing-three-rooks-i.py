"""
3256. Maximum Value Sum by Placing Three Rooks I
https://leetcode.com/problems/maximum-value-sum-by-placing-three-rooks-i/

Pattern: Keep three cells per row, then try non-attacking triples
Time: O(m n log n + m^3)  Space: O(m)
Place three rooks on an m by n board so that no two share a
row or a column, and maximize the sum of the chosen cells.
3 ≤ m, n ≤ 100, and cell values may be negative.

EN:
Three rooks need three different rows and three different
columns. In any row, at most two columns can be blocked by
the other two rooks, so one of that row's three largest cells
is always still free. It is therefore enough to keep those
three cells from every row. Among the kept cells, every
triple whose rows and columns are all distinct is a legal
placement, and the largest such sum is the answer.

UZ:
Uchta ruh uch xil qator va uch xil ustun talab qiladi.
Har qanday qatorda qolgan ikki ruh eng ko'pi bilan ikkita
ustunni band qilishi mumkin, shuning uchun shu qatorning
uchta eng katta katagidan biri doim bo'sh qoladi. Demak,
har qatordan shu uch katakni saqlash yetarli. Saqlangan
kataklar orasida qatorlari va ustunlari hammasi har xil
bo'lgan har bir uchlik qonuniy joylashuvdir, va eng katta
shu yig'indi javobdir.
"""


from typing import List
from itertools import combinations


class Solution:
    def maximumValueSum(self, board: List[List[int]]) -> int:
        rows = len(board)
        cols = len(board[0])
        top = []
        for r in range(rows):
            order = sorted(range(cols), key=lambda c: board[r][c], reverse=True)
            for c in order[:3]:
                top.append((board[r][c], r, c))
        best = -10**18
        for a, b, c in combinations(top, 3):
            if len({a[1], b[1], c[1]}) == 3 and len({a[2], b[2], c[2]}) == 3:
                best = max(best, a[0] + b[0] + c[0])
        return best
