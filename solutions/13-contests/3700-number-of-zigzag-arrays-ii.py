"""
3700. Number of ZigZag Arrays II
https://leetcode.com/problems/number-of-zigzag-arrays-ii/

Pattern: Matrix exponentiation of rise and fall ending states
Time: O((r - l)^3 log n)  Space: O((r - l)^2)
Count arrays of length n with values in [l, r], no equal neighbors,
and no three consecutive strictly increasing or decreasing values.
Return the count modulo 1e9+7. n ≤ 1e9 and r ≤ 75.

EN:
Map the allowed values to 0..m-1 and keep two states for each value:
arrays that end with a rise, and arrays that end with a fall. A rise
to x can only follow a fall from a smaller value, and a fall to x can
only follow a rise from a larger value. Those transitions form a
matrix of size 2m. Start from every valid length-2 array, raise the
matrix to the power n-2 with binary exponentiation, and sum the final
states. Products are reduced modulo 1e9+7 in small blocks so the
64-bit matrix products do not overflow.

UZ:
Ruxsat etilgan qiymatlarni 0..m-1 ga o'tkazamiz va har bir qiymat
uchun ikki holat saqlaymiz: ko'tarilish bilan tugagan massivlar va
tushish bilan tugagan massivlar. x ga ko'tarilish faqat kichikroq
qiymatdagi tushishdan keyin, x ga tushish esa faqat kattaroq
qiymatdagi ko'tarilishdan keyin mumkin. Bu o'tishlar 2m o'lchamli
matritsa hosil qiladi. Har bir yaroqli uzunlik-2 massivdan boshlab,
matritsani ikkilik darajaga ko'tarish bilan n-2 darajaga chiqaramiz
va yakuniy holatlarni qo'shamiz. Ko'paytmalar 1e9+7 bo'yicha kichik
bloklarda qisqartiriladi, shunda 64 bitli matritsa ko'paytmalari
toshib ketmaydi.
"""

import numpy as np


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        m = r - l + 1
        size = 2 * m
        M = np.zeros((size, size), dtype=np.int64)
        for x in range(m):
            for y in range(x):
                M[m + y, x] = 1
            for y in range(x + 1, m):
                M[y, m + x] = 1

        def matmul(a, b):
            out = np.zeros((size, size), dtype=np.int64)
            for s in range(0, size, 4):
                out = (out + a[:, s : s + 4] @ b[s : s + 4, :]) % MOD
            return out

        def matvec(a, v):
            out = np.zeros(size, dtype=np.int64)
            for s in range(0, size, 4):
                out = (out + a[:, s : s + 4] @ v[s : s + 4]) % MOD
            return out

        vec = np.zeros(size, dtype=np.int64)
        for v in range(m):
            vec[v] = v
            vec[m + v] = m - 1 - v
        exp = n - 2
        base = M
        while exp:
            if exp & 1:
                vec = matvec(base, vec)
            exp >>= 1
            if exp:
                base = matmul(base, base)
        return int(vec.sum() % MOD)
