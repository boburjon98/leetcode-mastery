"""
3753. Total Waviness of Numbers in Range II
https://leetcode.com/problems/total-waviness-of-numbers-in-range-ii/

Pattern: Digit DP counting peaks and valleys up to a bound
Time: O(log(num2) * 10^2) states, each trying 10 digits
Space: O(log(num2) * 10^2)
Waviness is the number of peaks and valleys among the interior
digits. Sum it over [num1, num2]. num2 ≤ 1e15.

EN:
Count the waviness of every integer from 1 through a bound, then
subtract the count through num1 - 1. The digit DP walks the bound,
tracks whether the prefix is still tight, whether a non-leading
digit has started, and the previous two digits. A newly placed
digit closes a peak or a valley at the previous digit when that
digit is strictly above or strictly below both neighbors. Leading
zeros do not start the number and never form a peak or valley.

UZ:
1 dan chegaragacha bo'lgan har bir butun sonning to'lqinligini
sanaymiz, so'ng num1 - 1 gacha bo'lgan hisobni ayiramiz. Raqam DP
chegarani yuradi, prefiks hali chegarada ekanini, noldan farqli
raqam boshlanganini va oldingi ikki raqamni eslab qoladi. Yangi
qo'yilgan raqam oldingi raqam ikkala qo'shnisidan qat'iy katta
yoki qat'iy kichik bo'lsa, o'sha raqamda cho'qqi yoki vodiy
yopiladi. Yetakchi nollar sonni boshlamaydi va cho'qqi yoki vodiy
hosil qilmaydi.
"""


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def count_upto(bound: int) -> int:
            if bound <= 0:
                return 0
            s = str(bound)
            n = len(s)
            memo = {}

            def dfs(pos, tight, started, prev, pprev):
                key = (pos, tight, started, prev, pprev)
                if key in memo:
                    return memo[key]
                if pos == n:
                    return (1, 0)
                limit = ord(s[pos]) - 48 if tight else 9
                cnt = 0
                wav = 0
                for d in range(limit + 1):
                    ntight = tight and d == limit
                    extra = 0
                    if not started and d == 0:
                        c, w = dfs(pos + 1, ntight, False, -1, -1)
                    else:
                        if started and pprev != -1:
                            if (prev > pprev and prev > d) or (prev < pprev and prev < d):
                                extra = 1
                        npprev = prev if started else -1
                        c, w = dfs(pos + 1, ntight, True, d, npprev)
                    cnt += c
                    wav += w + extra * c
                memo[key] = (cnt, wav)
                return memo[key]

            return dfs(0, True, False, -1, -1)[1]

        return count_upto(num2) - count_upto(num1 - 1)
