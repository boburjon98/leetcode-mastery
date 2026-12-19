"""
3671. Sum of Beautiful Subsequences
https://leetcode.com/problems/sum-of-beautiful-subsequences/

Pattern: Multiples Fenwick count, then gcd inclusion
Time: O(M log M · D)  Space: O(M)
Sum g times the number of strictly increasing subsequences whose gcd
is exactly g. n ≤ 1e4 and values ≤ 7e4, so a pass over multiples of
each g is enough.

EN:
For each g, collect every array value that is a multiple of g, keep
those occurrences in index order, and compress the values by dividing
by g. A Fenwick tree stores, for each compressed value, how many
strictly increasing subsequences end there. Each new occurrence adds
one plus the count of earlier occurrences with a smaller value. The
total for g counts strictly increasing subsequences whose gcd is a
multiple of g. Walking g from large to small, subtract the already
corrected counts of its proper multiples. What remains is the count
for gcd exactly g, and the beauty sum adds g times that count,
modulo 1e9+7.

UZ:
Har g uchun g ga karrali barcha massiv qiymatlarini yig'amiz, bu
uchrashlarni indeks tartibida saqlaymiz va qiymatlarni g ga bo'lib
siqamiz. Fenwick daraxti har siqilgan qiymat uchun u yerda
tugaydigan qat'iy o'suvchi qismketma-ketliklar sonini saqlaydi. Har
yangi uchrash birni va kichikroq qiymatli oldingi uchrashlar sonini
qo'shadi. g uchun jami gcd g ga karrali bo'lgan qat'iy o'suvchi
qismketma-ketliklarni sanaydi. g ni kattadan kichikka yurib, uning
haqiqiy karralilarining allaqachon tuzatilgan sonlarini ayiramiz.
Qolgani gcd aynan g bo'lgan son, va go'zallik yig'indisi g ni shu
songa ko'paytirib qo'shadi, 1e9+7 modulida.
"""


class Solution:
    def totalBeauty(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        mx = max(nums)
        pos = [[] for _ in range(mx + 1)]
        for i, x in enumerate(nums):
            pos[x].append(i)

        cnt = [0] * (mx + 1)
        for g in range(1, mx + 1):
            items = []
            for val in range(g, mx + 1, g):
                for i in pos[val]:
                    items.append((i, val // g))
            if not items:
                continue
            items.sort()
            size = mx // g
            bit = [0] * (size + 2)

            def add(i, v):
                while i <= size:
                    bit[i] = (bit[i] + v) % MOD
                    i += i & -i

            def query(i):
                s = 0
                while i:
                    s = (s + bit[i]) % MOD
                    i -= i & -i
                return s

            total = 0
            for _, v in items:
                ways = 1 + query(v - 1)
                if ways >= MOD:
                    ways -= MOD
                total += ways
                add(v, ways)
            cnt[g] = total % MOD

        ans = 0
        for g in range(mx, 0, -1):
            for multiple in range(g * 2, mx + 1, g):
                cnt[g] = (cnt[g] - cnt[multiple]) % MOD
            ans = (ans + g * cnt[g]) % MOD
        return ans
