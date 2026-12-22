"""
3459. Length of Longest V-Shaped Diagonal Segment
https://leetcode.com/problems/length-of-longest-v-shaped-diagonal-segment/

Pattern: Directional DP for straight runs, then one clockwise turn
Time: O(n * m)  Space: O(n * m)
Grid cells are 0, 1, or 2. A V-shaped diagonal starts at 1,
then follows 2, 0, 2, 0, ... along one diagonal, and may make
at most one clockwise 90-degree turn. Return the longest such
segment length, or 0 if none exists. n, m ≤ 500.

EN:
Precompute, for every cell that holds 0 or 2, how far the
alternating sequence can continue straight in each diagonal
direction. Then recompute the same starts while still allowing
one clockwise turn: from a cell the path may keep going
straight with the turn unused, or turn now and follow the
already computed straight run in the new direction. Every 1
is a valid start of length 1; the answer also considers 1 plus
the best turnable run that begins on the next cell with a 2.

UZ:
0 yoki 2 turgan har bir katak uchun ketma-ketlik har bir
diagonal yo'nalishda qancha davom etishini oldindan hisoblaymiz.
Keyin xuddi shu boshlanishlarni bitta soat yo'nalishidagi
burilishga ruxsat berib qayta hisoblaymiz: katakdan yo'l
burilishsiz to'g'ri davom etishi yoki hozir burilib yangi
yo'nalishdagi tayyor to'g'ri yurishni olishi mumkin. Har bir 1
uzunligi 1 bo'lgan yaroqli boshlanish; javob yana 1 va keyingi
katakdagi 2 dan boshlanadigan eng yaxshi burilishli yurishni
ham hisobga oladi.
"""

from array import array
from typing import List


class Solution:
    def lenOfVDiagonal(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        dirs = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
        size = n * m * 4 * 2
        go = array("H", [0]) * size
        turnable = array("H", [0]) * size

        def ix(r, c, d, e):
            return ((((r * m + c) * 4 + d) * 2) + (0 if e == 0 else 1))

        def order(d):
            dr, dc = dirs[d]
            rows = range(n - 1, -1, -1) if dr == 1 else range(n)
            cols = range(m - 1, -1, -1) if dc == 1 else range(m)
            for r in rows:
                for c in cols:
                    yield r, c

        for d in range(4):
            dr, dc = dirs[d]
            for r, c in order(d):
                for e in (0, 2):
                    if grid[r][c] != e:
                        continue
                    nxt = 2 if e == 0 else 0
                    nr, nc = r + dr, c + dc
                    add = 0
                    if 0 <= nr < n and 0 <= nc < m:
                        add = go[ix(nr, nc, d, nxt)]
                    go[ix(r, c, d, e)] = 1 + add

        for d in range(4):
            dr, dc = dirs[d]
            nd = (d + 1) % 4
            cdr, cdc = dirs[nd]
            for r, c in order(d):
                for e in (0, 2):
                    if grid[r][c] != e:
                        continue
                    nxt = 2 if e == 0 else 0
                    nr, nc = r + dr, c + dc
                    add = 0
                    if 0 <= nr < n and 0 <= nc < m:
                        add = turnable[ix(nr, nc, d, nxt)]
                    best = 1 + add
                    tr, tc = r + cdr, c + cdc
                    if 0 <= tr < n and 0 <= tc < m:
                        turned = go[ix(tr, tc, nd, nxt)]
                        if 1 + turned > best:
                            best = 1 + turned
                    turnable[ix(r, c, d, e)] = best

        ans = 0
        for r in range(n):
            for c in range(m):
                if grid[r][c] != 1:
                    continue
                if ans < 1:
                    ans = 1
                for d in range(4):
                    dr, dc = dirs[d]
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m:
                        cand = 1 + turnable[ix(nr, nc, d, 2)]
                        if cand > ans:
                            ans = cand
        return ans
