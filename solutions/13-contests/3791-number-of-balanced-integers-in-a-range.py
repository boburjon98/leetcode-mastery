"""
3791. Number of Balanced Integers in a Range
https://leetcode.com/problems/number-of-balanced-integers-in-a-range/

Pattern: Digit DP (odd/even place sums)
Time: O(log high · 9 · 90)  Space: O(log high · 90)
Count x in [low,high] with ≥2 digits and odd-pos sum = even-pos sum.

EN:
    Range count = f(high) − f(low−1). For each length < digits(n), DP over
    positions with running odd−even diff; skip leading zeros. Tight DP for
    the exact length. Accept only started and diff == 0.

UZ:
Oraliq = f(high) − f(low−1). n dan qisqa uzunliklar uchun DP: pozitsiya +
toq−juft farq; yetakchi nol yo'q. Aniq uzunlik uchun tight DP. started va
diff == 0 bo'lganlarni sanaymiz.
"""

from functools import lru_cache


class Solution:
    def countBalanced(self, low: int, high: int) -> int:
        def count_upto(n: int) -> int:
            if n <= 0:
                return 0
            s = str(n)
            L = len(s)
            ans = 0
            for length in range(2, L):

                @lru_cache(None)
                def dp(pos: int, diff: int, started: bool) -> int:
                    if pos == length:
                        return 1 if started and diff == 0 else 0
                    res = 0
                    for d in range(10):
                        if not started and d == 0:
                            continue
                        nd = d if (pos + 1) % 2 == 1 else -d
                        res += dp(pos + 1, diff + nd, True)
                    return res

                ans += dp(0, 0, False)

            @lru_cache(None)
            def dpt(pos: int, diff: int, tight: bool, started: bool) -> int:
                if pos == L:
                    return 1 if started and diff == 0 else 0
                up = int(s[pos]) if tight else 9
                res = 0
                for d in range(0, up + 1):
                    ntight = tight and d == up
                    if not started and d == 0:
                        continue
                    nd = d if (pos + 1) % 2 == 1 else -d
                    res += dpt(pos + 1, diff + nd, ntight, True)
                return res

            ans += dpt(0, 0, True, False)
            return ans

        return count_upto(high) - count_upto(low - 1)
