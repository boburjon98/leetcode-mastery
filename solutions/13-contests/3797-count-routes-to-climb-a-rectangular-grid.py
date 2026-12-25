"""
3797. Count Routes to Climb a Rectangular Grid
https://leetcode.com/problems/count-routes-to-climb-a-rectangular-grid/

Pattern: Row DP with prefix sums and a side-move state
Time: O(n · m)  Space: O(m)
Count routes from the bottom row to the top row. Each move stays
on the row or steps one row up, with Euclidean length at most d,
and two sideways moves cannot happen in a row. n, m ≤ 750.

EN:
Keep two counts for every cell of the current row: routes that
arrived by an upward move or started there, and routes that arrived
by a sideways move. A sideways move may leave only a cell of the
first kind, and its reach is d columns. An upward move may leave
either kind, and its column reach is the largest offset whose
diagonal still fits in d. Prefix sums add every source inside that
reach in linear time. Blocked cells stay at zero. On the top row,
a route may stop after either kind of arrival, so the answer is the
sum of both counts, modulo 1e9+7.

UZ:
Joriy qatorning har bir katagi uchun ikki hisob saqlanadi: yuqoriga
yurish bilan kelgan yoki shu yerda boshlangan marshrutlar va yon
yurish bilan kelgan marshrutlar. Yon yurish faqat birinchi turdagi
katakdan chiqishi mumkin va uning yetishi d ustun. Yuqoriga yurish
ikkala turdan ham chiqishi mumkin va uning ustun yetishi diagonali
hali d ga sig'adigan eng katta siljishdir. Prefiks yig'indilar shu
yetishdagi har bir manbani chiziqli vaqtda qo'shadi. Bloklangan
kataklar nolda qoladi. Yuqori qatorda marshrut ikkala kelishdan
keyin ham to'xtashi mumkin, shuning uchun javob ikkala hisobning
yig'indisi, 1e9+7 modulida.
"""


class Solution:
    def numberOfRoutes(self, grid: list[str], d: int) -> int:
        MOD = 10**9 + 7
        n = len(grid)
        m = len(grid[0])
        horiz = d
        vert = 0
        while (vert + 1) * (vert + 1) + 1 <= d * d:
            vert += 1

        def add_range(src, reach):
            pref = [0] * (m + 1)
            for i, v in enumerate(src):
                pref[i + 1] = pref[i] + v
            out = [0] * m
            for c in range(m):
                if grid_row[c] == '#':
                    continue
                l = max(0, c - reach)
                r = min(m - 1, c + reach)
                out[c] = (pref[r + 1] - pref[l]) % MOD
            return out

        # ways standing on current row, last move was not horizontal / horizontal
        up = [1 if grid[n - 1][c] == '.' else 0 for c in range(m)]
        side = [0] * m
        for r in range(n - 1, -1, -1):
            grid_row = grid[r]
            # horizontal moves from cells whose last move was not horizontal
            if horiz >= 1:
                reached = add_range(up, horiz)
                side = [0] * m
                for c in range(m):
                    if grid_row[c] == '.':
                        side[c] = (reached[c] - up[c]) % MOD
            else:
                side = [0] * m
            if r == 0:
                ans = 0
                for c in range(m):
                    if grid_row[c] == '.':
                        ans = (ans + up[c] + side[c]) % MOD
            else:
                grid_row = grid[r - 1]
                src = [(up[c] + side[c]) % MOD for c in range(m)]
                up = add_range(src, vert)
        return ans
