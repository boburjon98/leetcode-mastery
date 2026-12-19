"""
3906. Count Good Integers on a Grid Path
https://leetcode.com/problems/count-good-integers-on-a-grid-path/

Pattern: Digit DP on a 4×4 padded grid path
Time: O(16·2·10·8·10) per bound  Space: O(same)
Pad x to 16 digits, walk 3 D + 3 R from (0,0); count non-decreasing path digits.

EN:
    Mark the 7 path cells. Digit-DP over the 16-digit padding of x: when a
    cell is on the path, keep the last path digit non-decreasing. Answer
    f(r) − f(l−1).

UZ:
7 ta yo'l katakchasini belgilaymiz. x ni 16 xonaga to'ldirib digit DP:
yo'ldagi katakda oxirgi yo'l raqami kamaymasligi kerak. Javob f(r) − f(l−1).
"""


class Solution:
    def countGoodIntegersOnPath(self, l: int, r: int, directions: str) -> int:
        cells = [0]
        row = col = 0
        for d in directions:
            if d == "D":
                row += 1
            else:
                col += 1
            cells.append(row * 4 + col)
        on_path = [False] * 16
        for c in cells:
            on_path[c] = True
        path_at = [-1] * 16
        for i, c in enumerate(cells):
            path_at[c] = i

        def count_upto(x: int) -> int:
            if x < 0:
                return 0
            s = f"{x:016d}"
            # dp[tight][started_path][last digit][path_idx]
            # path_idx = how many path cells already filled (0..7)
            from functools import lru_cache

            @lru_cache(None)
            def dfs(pos: int, tight: int, last: int, pidx: int) -> int:
                if pos == 16:
                    return 1 if pidx == 7 else 0
                ans = 0
                up = int(s[pos]) if tight else 9
                for dig in range(up + 1):
                    nt = 1 if tight and dig == up else 0
                    nlast, npidx = last, pidx
                    if on_path[pos]:
                        if pidx > 0 and dig < last:
                            continue
                        nlast = dig
                        npidx = pidx + 1
                    ans += dfs(pos + 1, nt, nlast, npidx)
                return ans

            return dfs(0, 1, 0, 0)

        return count_upto(r) - count_upto(l - 1)
