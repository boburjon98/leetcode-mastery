"""
3653. XOR After Range Multiplication Queries I
https://leetcode.com/problems/xor-after-range-multiplication-queries-i/

Pattern: Apply each strided range multiply, then XOR the array
Time: O(q * n)  Space: O(n)
Each query multiplies nums[l], nums[l+k], ... while the index
stays ≤ r, modulo 1e9+7. Return the XOR of the final array.
n, q ≤ 1e3.

EN:
The limits are small enough to simulate every query directly.
A copy of the array is updated so the input stays unchanged.
For one query, the index starts at l and advances by k, and
each visited value is multiplied by v and reduced modulo
1e9+7. After every query has been applied, the answer is the
bitwise XOR of the resulting values.

UZ:
Chegaralar har bir so'rovni to'g'ridan-to'g'ri simulyatsiya
qilish uchun yetarlicha kichik. Kirish o'zgarmasligi uchun
massiv nusxasi yangilanadi. Bitta so'rovda indeks l dan
boshlanadi va k ga oshadi, tashrif buyurilgan har bir qiymat
v ga ko'paytiriladi va 1e9+7 bo'yicha qoldiq olinadi. Barcha
so'rovlar bajarilgach, javob hosil bo'lgan qiymatlarning
bitli XOR i bo'ladi.
"""


from typing import List


class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        MOD = 10**9 + 7
        a = nums[:]
        for l, r, k, v in queries:
            for i in range(l, r + 1, k):
                a[i] = a[i] * v % MOD
        ans = 0
        for x in a:
            ans ^= x
        return ans
