"""
3463. Check If Digits Are Equal in String After Operations II
https://leetcode.com/problems/check-if-digits-are-equal-in-string-after-operations-ii/

Pattern: Binomial row mod 10 via Lucas CRT
Time: O(n log n)  Space: O(n)
Repeatedly replace digits with pairwise sums mod 10 until two
digits remain; return whether those two are equal. n ≤ 1e5.

EN:
After n - 2 rounds the two survivors are weighted sums of the
original digits with weights C(n - 2, i) mod 10. Compute those
sums mod 2 by XORing digits at Lucas-odd indices, and mod 5 by
Lucas theorem for p = 5. Combine the two residues with CRT to
recover each final digit mod 10, then compare them.

UZ:
n - 2 raunddan keyin ikkita qolgan raqam asl raqamlarning
C(n - 2, i) mod 10 vaznli yig'indisidir. Shu yig'indilarni
mod 2 da Lucas-toq indekslardagi raqamlarni XOR qilib, mod 5
da p = 5 uchun Lucas teoremasidan hisoblaymiz. Ikkala qoldiqni
CRT bilan birlashtirib har bir yakuniy raqamni mod 10 da
tiklaymiz, keyin ularni solishtiramiz.
"""


class Solution:
    def hasSameDigits(self, s: str) -> bool:
        n = len(s)
        m = n - 2
        digits = [ord(c) - 48 for c in s]

        def sum_mod2(offset: int) -> int:
            total = 0
            i = m
            while True:
                total ^= digits[i + offset] & 1
                if i == 0:
                    break
                i = (i - 1) & m
            return total

        def comb_small(a, b):
            if b < 0 or b > a:
                return 0
            num = 1
            den = 1
            for i in range(b):
                num *= a - i
                den *= i + 1
            return (num // den) % 5

        def lucas5(nn, kk):
            res = 1
            while nn or kk:
                ni = nn % 5
                ki = kk % 5
                if ki > ni:
                    return 0
                res = res * comb_small(ni, ki) % 5
                nn //= 5
                kk //= 5
            return res

        def sum_mod5(offset: int) -> int:
            total = 0
            for i in range(m + 1):
                c = lucas5(m, i)
                if c:
                    total = (total + c * digits[i + offset]) % 5
            return total

        a0, a1 = sum_mod2(0), sum_mod2(1)
        b0, b1 = sum_mod5(0), sum_mod5(1)
        v0 = (5 * a0 + 6 * b0) % 10
        v1 = (5 * a1 + 6 * b1) % 10
        return v0 == v1
