"""
3490. Count Beautiful Numbers
https://leetcode.com/problems/count-beautiful-numbers/

Pattern: Digit DP on product divisible by digit sum
Time: O(digits * states)  Space: O(states)
Count integers in [l, r] whose digit product is divisible by
their digit sum. 1 ≤ l ≤ r < 1e9.

EN:
Count beautiful numbers up to x with digit DP, then answer
count(r) - count(l - 1). The state tracks position, tight
bound, whether a non-zero digit has started, running product
and sum, and whether a zero digit already appeared. A finished
number with a zero is always beautiful. Otherwise require the
sum to divide the product. Leading zeros keep the product at 1
and the sum at 0 until the first real digit.

UZ:
x gacha go'zal sonlarni raqam DP bilan sanab, javobni
count(r) - count(l - 1) qilib olamiz. Holat pozitsiya, tight
chegara, noldan boshqa raqam boshlanganligi, joriy ko'paytma
va yig'indi hamda nol raqam allaqachon uchraganligini kuzatadi.
Nol raqamli tugagan son har doim go'zal. Aks holda yig'indi
ko'paytmani bo'lishi kerak. Boshidagi nollar birinchi haqiqiy
raqamgacha ko'paytmani 1 va yig'indini 0 da saqlaydi.
"""


class Solution:
    def beautifulNumbers(self, l: int, r: int) -> int:
        def count_upto(x: int) -> int:
            if x <= 0:
                return 0
            s = str(x)
            n = len(s)
            memo = {}

            def dp(i, tight, started, prod, sm, has_zero):
                if i == n:
                    if not started:
                        return 0
                    if has_zero:
                        return 1
                    return 1 if sm and prod % sm == 0 else 0
                key = (i, tight, started, prod, sm, has_zero)
                if key in memo:
                    return memo[key]
                limit = ord(s[i]) - 48 if tight else 9
                total = 0
                for d in range(limit + 1):
                    nt = tight and d == limit
                    if not started and d == 0:
                        total += dp(i + 1, nt, False, 1, 0, False)
                    elif d == 0 or has_zero:
                        total += dp(i + 1, nt, True, 0, 0, True)
                    else:
                        total += dp(i + 1, nt, True, prod * d, sm + d, False)
                memo[key] = total
                return total

            return dp(0, True, False, 1, 0, False)

        return count_upto(r) - count_upto(l - 1)
