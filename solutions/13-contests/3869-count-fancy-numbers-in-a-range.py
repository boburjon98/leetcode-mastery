"""
3869. Count Fancy Numbers in a Range
https://leetcode.com/problems/count-fancy-numbers-in-a-range/

Pattern: Digit DP
Time: O(D³ log² r)  Space: O(D² log² r)  (D=10)
Fancy ⇔ digits strictly mono (good) OR digit-sum is good. r ≤ 10^15.

EN:
    check(s): digit-sum good — for s<100, not a multiple of 11; for
    s≥100 (always 1ab), need 1 < tens < units. Digit DP over
    (pos, sum, prev, mono-state, tight): state 0=leading/one digit,
    1=inc, 2=dec, 3=broken. Leaf: count if mono else if check(sum).
    Answer count(r) − count(l−1).

UZ:
check(s): yig'indi yaxshi — s<100 da 11 ga karrali emas; s≥100 da
1 < o'nlik < birlik. Digit DP (pos, sum, prev, mono, tight): 0=yetakchi,
1=o'suvchi, 2=kamayuvchi, 3=buzilgan. Barg: mono bo'lsa yoki check(sum).
Javob: count(r) − count(l−1).
"""

from functools import cache


class Solution:
    def countFancy(self, l: int, r: int) -> int:
        def check(s: int) -> bool:
            if s < 100:
                return s % 11 != 0
            return 1 < s // 10 % 10 < s % 10

        def calc(x: int) -> int:
            num = str(x)

            @cache
            def dfs(pos: int, s: int, prev: int, st: int, lim: bool) -> int:
                if pos >= len(num):
                    if st != 3:
                        return 1
                    return int(check(s))
                up = int(num[pos]) if lim else 9
                res = 0
                for i in range(up + 1):
                    nxt_st = st
                    if st == 0:
                        if prev == 0:
                            nxt_st = 0
                        elif i > prev:
                            nxt_st = 1
                        elif i < prev:
                            nxt_st = 2
                        else:
                            nxt_st = 3
                    elif st == 1:
                        nxt_st = 1 if i > prev else 3
                    elif st == 2:
                        nxt_st = 2 if i < prev else 3
                    else:
                        nxt_st = 3
                    res += dfs(pos + 1, s + i, i, nxt_st, lim and i == up)
                return res

            return dfs(0, 0, 0, 0, True)

        return calc(r) - calc(l - 1)
