"""
3405. Count the Number of Arrays with K Matching Adjacent Elements
https://leetcode.com/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/

Pattern: Choose match positions, then fill runs
Time: O(n)  Space: O(n)
Count arrays of length n whose values lie in [1, m] and
that have exactly k adjacent equal pairs. Return the count
modulo 1e9+7. n, m ≤ 1e5.

EN:
An array of length n has n-1 adjacent pairs, so k outside
that range is impossible. If only one value is allowed,
every pair matches, so the count is 1 when k is n-1 and 0
otherwise. Otherwise choose which k of the n-1 pairs are
the matches; there are C(n-1, k) ways. Those matches split
the array into n-k runs of equal values. The first run has
m choices, and each later run must differ from the run
before it, so it has m-1 choices. Multiply the combination
by m and by (m-1) raised to the number of later runs, all
modulo 1e9+7.

UZ:
Uzunligi n bo'lgan massivda n-1 ta qo'shni juftlik bor,
shuning uchun bu oraliqdan tashqaridagi k mumkin emas.
Faqat bitta qiymat ruxsat etilsa, har bir juftlik mos
keladi, shuning uchun k n-1 bo'lsa javob 1, aks holda 0.
Aks holda n-1 juftlikdan qaysi k tasi mos kelishini
tanlaymiz; C(n-1, k) usul bor. Bu mosliklar massivni n-k
ta teng qiymatli bo'lakka ajratadi. Birinchi bo'lak uchun
m ta tanlov bor, keyingi har bir bo'lak oldingisidan farq
qilishi kerak, shuning uchun m-1 ta tanlov bor.
Kombinatsiyani m ga va keyingi bo'laklar soniga ko'tarilgan
(m-1) ga ko'paytiramiz, hammasi 1e9+7 modulida.
"""


class Solution:
    def countGoodArrays(self, n: int, m: int, k: int) -> int:
        MOD = 10**9 + 7
        if k < 0 or k > n - 1:
            return 0
        if m == 1:
            return 1 if k == n - 1 else 0
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i % MOD
        inv = [1] * n
        inv[n - 1] = pow(fact[n - 1], MOD - 2, MOD)
        for i in range(n - 1, 0, -1):
            inv[i - 1] = inv[i] * i % MOD
        comb = fact[n - 1] * inv[k] % MOD * inv[n - 1 - k] % MOD
        return comb * m % MOD * pow(m - 1, n - k - 1, MOD) % MOD
