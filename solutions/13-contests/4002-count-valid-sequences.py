"""
4002. Count Valid Sequences
https://leetcode.com/problems/count-valid-sequences/

Pattern: Combinatorics (stars and bars + complement)
Time: O(n)  Space: O(n)
Even product ⇔ at least one even part.

EN:
    Ordered positive compositions of n into k parts: C(n−1, k−1). Subtract
    all-odd compositions: when (n−k) is even, write each part as 2aᵢ+1 so
    Σaᵢ=(n−k)/2 → C((n−k)/2 + k−1, k−1); else 0. Answer mod 10⁹+7 via
    factorials / inverse factorials.

UZ:
n ni k ta musbat qismga tartibli yozishlar: C(n−1, k−1). Juft ko'paytma
uchun hammasi toq bo'lganlardan ayiramiz: (n−k) juft bo'lsa har qism
2aᵢ+1 → Σaᵢ=(n−k)/2 → C((n−k)/2+k−1, k−1); aks holda 0. Javob 10⁹+7
bo'yicha faktorial/inversiya bilan.
"""


class Solution:
    def countValidSequences(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i % MOD
        invfact = [1] * n
        invfact[n - 1] = pow(fact[n - 1], MOD - 2, MOD)
        for i in range(n - 2, -1, -1):
            invfact[i] = invfact[i + 1] * (i + 1) % MOD

        def C(a: int, b: int) -> int:
            if b < 0 or b > a:
                return 0
            return fact[a] * invfact[b] % MOD * invfact[a - b] % MOD

        total = C(n - 1, k - 1)
        if (n - k) % 2 != 0:
            odd = 0
        else:
            s = (n - k) // 2
            odd = C(s + k - 1, k - 1)
        return (total - odd) % MOD
