"""
3276. Select Cells in Grid With Maximum Score
https://leetcode.com/problems/select-cells-in-grid-with-maximum-score/

Pattern: Map each value to its rows, then bitmask DP
Time: O(v * m * 2^m)  Space: O(2^m)
Choose one or more cells, at most one per row, with distinct
values, and maximize their sum. Rows and columns are at most
10, and each value is at most 100.

EN:
A value can be taken from any row that contains it, and only
once. Record those rows, then consider each distinct value in
turn. For every set of already used rows, the choice is to
leave the value unused or to place it in one free row that
contains it. The row bitmask keeps the one-cell-per-row rule,
and visiting each value once keeps the chosen values unique.
The best score over every mask is the answer.

UZ:
Qiymatni shu qiymat bor har qanday qatordan olish mumkin va
faqat bir marta. Shu qatorlarni yozib qo'ying, keyin har bir
noyob qiymatni navbat bilan ko'rib chiqing. Allaqachon
ishlatilgan qatorlarning har bir to'plami uchun tanlov
qiymatni ishlatmaslik yoki uni shu qiymat bor bo'sh qatorga
qo'yishdir. Qator bitmaski har qatordan bitta katak qoidasini
saqlaydi, har qiymatni bir marta ko'rish esa tanlangan
qiymatlarni noyob qiladi. Barcha maskalar bo'yicha eng yaxshi
ball javobdir.
"""


from typing import List
from collections import defaultdict


class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        where = defaultdict(list)
        for r in range(rows):
            for x in grid[r]:
                if not where[x] or where[x][-1] != r:
                    where[x].append(r)
        dp = [0] * (1 << rows)
        for v in sorted(where):
            ndp = dp[:]
            for mask in range(1 << rows):
                for r in where[v]:
                    if mask & (1 << r):
                        continue
                    nmask = mask | (1 << r)
                    ndp[nmask] = max(ndp[nmask], dp[mask] + v)
            dp = ndp
        return max(dp)
