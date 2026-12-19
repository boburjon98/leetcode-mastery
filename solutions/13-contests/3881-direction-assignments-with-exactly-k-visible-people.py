"""
3881. Direction Assignments with Exactly K Visible People
https://leetcode.com/problems/direction-assignments-with-exactly-k-visible-people/

Pattern: Combinations over left and right sides
Time: O(n + k)  Space: O(n)
Count direction assignments where the person at pos sees exactly k
others. n ≤ 1e5, answer modulo 1e9+7.

EN:
A person left of pos is visible only when that person faces L, and a
person right of pos is visible only when that person faces R. The
person at pos may face either way and never changes the count. Choose
i visible people on the left and k - i on the right, for every i that
fits both sides. Multiply the binomial counts, sum those choices, and
multiply by 2 for the free direction at pos.

UZ:
pos dan chapdagi odam faqat L ga qarasa ko'rinadi, o'ngdagi odam esa
faqat R ga qarasa ko'rinadi. pos dagi odam istalgan tomonga qarashi
mumkin va sanoqni o'zgartirmaydi. Ikkala tomonga sig'adigan har i
uchun chapdan i ta, o'ngdan k - i ta ko'rinadigan odam tanlaymiz.
Binomial sonlarni ko'paytirib, shu tanlovlarni qo'shamiz va pos dagi
erkin yo'nalish uchun 2 ga ko'paytiramiz.
"""


class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        MOD = 10**9 + 7
        left = pos
        right = n - 1 - pos
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv = [1] * (n + 1)
        inv[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv[i - 1] = inv[i] * i % MOD

        def comb(a, b):
            if b < 0 or b > a:
                return 0
            return fact[a] * inv[b] % MOD * inv[a - b] % MOD

        ways = 0
        for i in range(0, k + 1):
            ways = (ways + comb(left, i) * comb(right, k - i)) % MOD
        return ways * 2 % MOD
