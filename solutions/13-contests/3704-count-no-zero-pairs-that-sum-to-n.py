"""
3704. Count No-Zero Pairs That Sum to N
https://leetcode.com/problems/count-no-zero-pairs-that-sum-to-n/

Pattern: Digit DP over carry and finished flags
Time: O(L · 9²)  Space: O(1)
Count ordered pairs of positive integers with no digit 0 that sum to n.
n ≤ 1e15, so the pairs cannot be enumerated.

EN:
Walk the digits of n from low to high. The state stores the carry and
whether each addend has already ended. An addend that has not ended
places a digit from 1 to 9, and after the units place it may stop by
placing a leading 0. An addend that has ended keeps placing 0. The two
digits plus the carry must match the current digit of n. After the last
digit, every state with carry 0 is a valid pair, including pairs where
one addend is shorter than n.

UZ:
n ning raqamlarini pastdan yuqoriga yuramiz. Holat ko'chirishni va har
qo'shiluvchi allaqachon tugaganini saqlaydi. Tugamagan qo'shiluvchi
1 dan 9 gacha raqam qo'yadi, birlar xonasidan keyin esa oldingi 0
qo'yib to'xtashi mumkin. Tugagan qo'shiluvchi 0 qo'yishda davom etadi.
Ikki raqam plus ko'chirish n ning joriy raqamiga mos kelishi kerak.
Oxirgi raqamdan keyin ko'chirish 0 bo'lgan har holat yaroqli juftlik,
shu jumladan bitta qo'shiluvchi n dan qisqa bo'lgan juftliklar.
"""


class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digits = [int(c) for c in str(n)][::-1]
        L = len(digits)
        # dp[carry][enda][endb]
        dp = [[[0] * 2 for _ in range(2)] for _ in range(2)]
        dp[0][0][0] = 1
        for pos in range(L):
            ndp = [[[0] * 2 for _ in range(2)] for _ in range(2)]
            target = digits[pos]
            for carry in range(2):
                for enda in range(2):
                    for endb in range(2):
                        ways = dp[carry][enda][endb]
                        if not ways:
                            continue
                        a_opts = []
                        if enda:
                            a_opts.append((0, 1))
                        else:
                            for d in range(1, 10):
                                a_opts.append((d, 0))
                            if pos > 0:
                                a_opts.append((0, 1))
                        b_opts = []
                        if endb:
                            b_opts.append((0, 1))
                        else:
                            for d in range(1, 10):
                                b_opts.append((d, 0))
                            if pos > 0:
                                b_opts.append((0, 1))
                        for da, na in a_opts:
                            for db, nb in b_opts:
                                s = da + db + carry
                                if s % 10 == target:
                                    ndp[s // 10][na][nb] += ways
            dp = ndp
        ans = 0
        for enda in range(2):
            for endb in range(2):
                ans += dp[0][enda][endb]
        return ans
