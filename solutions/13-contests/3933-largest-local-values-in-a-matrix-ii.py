"""
3933. Largest Local Values in a Matrix II
https://leetcode.com/problems/largest-local-values-in-a-matrix-ii/

Pattern: 2D sparse table range maximum
Time: O(n m log n log m)  Space: O(n m log n log m)
Count non-zero cells whose value-radius neighborhood, minus the four
exact-distance corners, has no strictly greater value. n, m ≤ 200.

EN:
Build a 2D sparse table of maxima: first double column spans on each
row, then double row spans for every column width. query(r1,c1,r2,c2)
returns the max of four overlapping power-of-two blocks, or 0 if the
rectangle is empty. For a non-zero cell x, the considered region is the
clipped square of radius x. Corners where both |dr| and |dc| equal x
are ignored. Two rectangle queries cover that region without the
corners: one drops a side column when a corner on that side exists,
the other drops a top or bottom row the same way. The cell is a local
maximum when both maxima are ≤ x. Zero cells never count.

UZ:
2D sparse table maksimallarni saqlaydi: avval har qatorda ustun
oraliqlari, keyin har bir ustun kengligi uchun qator oraliklari
ikkilanadi. query to'rtta ustma-ust blokning max ini, bo'sh to'rtburchak
uchun 0 ni qaytaradi. Nol bo'lmagan x uchun ko'riladigan soha radiusi x
bo'lgan kesilgan kvadrat. |dr| va |dc| ikkalasi ham x bo'lgan burchaklar
e'tiborsiz. Ikki so'rov shu sohani burchaksiz qoplaydi: biri burchak
bor tomondagi ustunni, ikkinchisi qatorni tashlaydi. Ikkala max ham
≤ x bo'lsa, katak lokal maksimum. Nol kataklar hisoblanmaydi.
"""

from typing import List


class Solution:
    def countLocalMaximums(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        logn = max(1, n.bit_length())
        logm = max(1, m.bit_length())
        st = [
            [[[0] * m for _ in range(n)] for _ in range(logm)]
            for _ in range(logn)
        ]
        for i in range(n):
            for j in range(m):
                st[0][0][i][j] = matrix[i][j]
        for kc in range(1, logm):
            span = 1 << (kc - 1)
            limit = m - (1 << kc) + 1
            for i in range(n):
                prev = st[0][kc - 1][i]
                row = st[0][kc][i]
                for j in range(limit):
                    a = prev[j]
                    b = prev[j + span]
                    row[j] = a if a >= b else b
        for kr in range(1, logn):
            span = 1 << (kr - 1)
            rlimit = n - (1 << kr) + 1
            for kc in range(logm):
                width = 1 << kc
                climit = m - width + 1
                for i in range(rlimit):
                    arow = st[kr - 1][kc][i]
                    brow = st[kr - 1][kc][i + span]
                    cur = st[kr][kc][i]
                    for j in range(climit):
                        a = arow[j]
                        b = brow[j]
                        cur[j] = a if a >= b else b

        def query(r1: int, c1: int, r2: int, c2: int) -> int:
            if r1 > r2 or c1 > c2:
                return 0
            kr = (r2 - r1 + 1).bit_length() - 1
            kc = (c2 - c1 + 1).bit_length() - 1
            a = st[kr][kc][r1][c1]
            b = st[kr][kc][r1][c2 - (1 << kc) + 1]
            c = st[kr][kc][r2 - (1 << kr) + 1][c1]
            d = st[kr][kc][r2 - (1 << kr) + 1][c2 - (1 << kc) + 1]
            return max(a, b, c, d)

        ans = 0
        for i in range(n):
            for j in range(m):
                x = matrix[i][j]
                if x == 0:
                    continue
                r1 = max(0, i - x)
                r2 = min(n - 1, i + x)
                c1 = max(0, j - x)
                c2 = min(m - 1, j + x)
                tl = i - x >= 0 and j - x >= 0
                tr = i - x >= 0 and j + x < m
                bl = i + x < n and j - x >= 0
                br = i + x < n and j + x < m
                side = query(
                    r1,
                    c1 + (1 if tl or bl else 0),
                    r2,
                    c2 - (1 if tr or br else 0),
                )
                vert = query(
                    r1 + (1 if tl or tr else 0),
                    c1,
                    r2 - (1 if bl or br else 0),
                    c2,
                )
                if max(side, vert) <= x:
                    ans += 1
        return ans
