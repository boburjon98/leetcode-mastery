"""
3966. Count Good Integers in a Range
https://leetcode.com/problems/count-good-integers-in-a-range/

Pattern: Digit DP (adjacent digit gap ≤ k)
Time: O(log r · 2 · 10 · 2 · 10)  Space: O(same)
Count x in [l,r] whose neighboring digits differ by at most k.

EN:
    Range count = f(r) − f(l−1). Digit DP with tight bound, last digit, and
    a started flag so leading zeros are ignored. After the first real digit,
    only place dig when abs(dig − last) ≤ k.

UZ:
Oraliq = f(r) − f(l−1). Digit DP: tight, oxirgi raqam, started. Yetakchi
nollar e'tiborsiz. Birinchi haqiqiy raqamdan keyin faqat abs(dig − last) ≤ k
bo'lgan dig qo'yiladi.
"""


class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def count_upto(x: int) -> int:
            if x < 0:
                return 0
            s = str(x)
            n = len(s)
            from functools import lru_cache

            @lru_cache(None)
            def dfs(pos: int, tight: int, last: int, started: int) -> int:
                if pos == n:
                    return 1
                ans = 0
                up = int(s[pos]) if tight else 9
                for dig in range(up + 1):
                    nt = 1 if tight and dig == up else 0
                    if not started:
                        if dig == 0:
                            ans += dfs(pos + 1, nt, -1, 0)
                        else:
                            ans += dfs(pos + 1, nt, dig, 1)
                    else:
                        if abs(dig - last) <= k:
                            ans += dfs(pos + 1, nt, dig, 1)
                return ans

            return dfs(0, 1, -1, 0)

        return count_upto(r) - count_upto(l - 1)
