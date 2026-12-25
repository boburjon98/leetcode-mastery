"""
3352. Count K-Reducible Numbers Less Than N
https://leetcode.com/problems/count-k-reducible-numbers-less-than-n/

Pattern: Bit-count steps, then digit DP below a binary bound
Time: O(L^2)  Space: O(L^2)
Count positive integers less than n that become 1 after at most
k replacements by their set-bit count. Answer modulo 1e9+7.
L = len(s) ≤ 800, 1 ≤ k ≤ 5.

EN:
A value larger than 1 first becomes its number of set bits, and
that bit count is at most L. Precompute how many further
replacements each bit count needs to reach 1. Then a digit DP
on the binary string counts, for every bit total, how many
positive integers below n have that many set bits. The number 1
needs no replacement. Any other integer needs one replacement
plus the steps of its bit count. Add the groups whose total
steps are at most k.

UZ:
1 dan katta qiymat avval o'zining bir bitlari soniga aylanadi va
bu son ko'pi bilan L. Har bir bit soni 1 ga yetishi uchun yana
necha almashtirish kerakligini oldindan hisoblaymiz. Keyin
ikkilik satr ustidagi raqam DP n dan kichik musbat sonlarni har
bir bit yig'indisi bo'yicha sanaydi. 1 soniga almashtirish
kerak emas. Boshqa har bir butun songa bitta almashtirish va
uning bit soni qadamlari kerak. Umumiy qadami ko'pi bilan k
bo'lgan guruhlarni qo'shamiz.
"""


class Solution:
    def countKReducibleNumbers(self, s: str, k: int) -> int:
        MOD = 10**9 + 7
        n = len(s)
        # steps to reduce a bit-count value down to 1
        steps = [0] * (n + 1)
        for x in range(2, n + 1):
            steps[x] = 1 + steps[bin(x).count('1')]

        # dp[i][tight][ones]: prefixes of length i
        dp = [[[0] * (n + 1) for _ in range(2)] for _ in range(n + 1)]
        dp[0][1][0] = 1
        for i in range(n):
            limit_bit = int(s[i])
            for tight in range(2):
                up = limit_bit if tight else 1
                for ones in range(i + 1):
                    cur = dp[i][tight][ones]
                    if not cur:
                        continue
                    for bit in range(up + 1):
                        nt = 1 if tight and bit == up else 0
                        dp[i + 1][nt][ones + bit] = (
                            dp[i + 1][nt][ones + bit] + cur
                        ) % MOD

        counts = [dp[n][0][ones] for ones in range(n + 1)]
        # drop the integer 0, which is not positive
        counts[0] = (counts[0] - 1) % MOD

        ans = 0
        if int(s, 2) > 1:
            ans = 1  # the integer 1 is already reduced
        if k >= 1:
            # other powers of two need exactly one replacement
            extra = counts[1] - (1 if int(s, 2) > 1 else 0)
            ans = (ans + extra) % MOD
        for ones in range(2, n + 1):
            if 1 + steps[ones] <= k:
                ans = (ans + counts[ones]) % MOD
        return ans % MOD
