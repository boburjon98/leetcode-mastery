"""
3539. Find Sum of Array Product of Magical Sequences
https://leetcode.com/problems/find-sum-of-array-product-of-magical-sequences/

Pattern: Count index frequencies with a carry DP, then restore permutations
Time: O(n * m^2 * k)  Space: O(m^2 * k)
Sum nums products of length-m index sequences whose powers of two
add to a number with exactly k set bits. Answer modulo 1e9+7.
m ≤ 30, n ≤ 50.

EN:
A magical sequence is determined by how many times each index is
chosen. Walk the indices and decide the count of the current
index. Adding that count to the carry sets the current bit when
the total is odd, then shifts the carry right. Keep the sum of
products divided by the factorials of the chosen counts. After
every index, add the states that used m positions and whose bits
plus the leftover carry equal k. Multiply by m! to turn those
frequency sums back into ordered sequences.

UZ:
Sehrli ketma-ketlik har bir indeks necha marta tanlangani bilan
aniqlanadi. Indekslarni yurib, joriy indeks sonini tanlaymiz.
Shu sonni ko'chirishga qo'shganda, yig'indi toq bo'lsa joriy bit
o'rnatiladi, keyin ko'chirish o'ngga siljiydi. Ko'paytmalar
yig'indisini tanlangan sonlar faktoriallariga bo'lingan holda
saqlaymiz. Har bir indeksdan keyin m ta pozitsiya ishlatilgan
va bitlar plus qolgan ko'chirish k ga teng holatlarni qo'shamiz.
Bu chastota yig'indilarini tartibli ketma-ketliklarga qaytarish
uchun m! ga ko'paytiramiz.
"""

from typing import List


class Solution:
    def magicalSum(self, m: int, k: int, nums: List[int]) -> int:
        MOD = 10**9 + 7
        fact = [1] * (m + 1)
        for i in range(1, m + 1):
            fact[i] = fact[i - 1] * i % MOD
        invfact = [1] * (m + 1)
        invfact[m] = pow(fact[m], MOD - 2, MOD)
        for i in range(m, 0, -1):
            invfact[i - 1] = invfact[i] * i % MOD

        # state: (used, carry, bits) -> sum of products / factorials of counts
        cur = {(0, 0, 0): 1}
        for x in nums:
            pw = [1] * (m + 1)
            for c in range(1, m + 1):
                pw[c] = pw[c - 1] * x % MOD
            nxt = {}
            for (used, carry, bits), val in cur.items():
                for c in range(m - used + 1):
                    total = carry + c
                    nbits = bits + (total & 1)
                    if nbits > k:
                        continue
                    key = (used + c, total >> 1, nbits)
                    add = val * pw[c] % MOD * invfact[c] % MOD
                    nxt[key] = (nxt.get(key, 0) + add) % MOD
            cur = nxt

        ans = 0
        for (used, carry, bits), val in cur.items():
            if used == m and bits + carry.bit_count() == k:
                ans = (ans + val) % MOD
        return ans * fact[m] % MOD
