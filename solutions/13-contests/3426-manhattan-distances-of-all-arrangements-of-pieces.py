"""
3426. Manhattan Distances of All Arrangements of Pieces
https://leetcode.com/problems/manhattan-distances-of-all-arrangements-of-pieces/

Pattern: Pair contribution times combinations
Time: O(k)  Space: O(1)
Place k identical pieces on an m by n grid and sum the
Manhattan distances of every piece pair over every placement.
Return that sum modulo 1e9+7. m*n ≤ 1e5, so enumerating
placements is impossible.

EN:
Every unordered pair of cells appears in the same number of
placements: the remaining k-2 pieces can occupy any of the
other cells. So the answer is the sum of Manhattan distances
over all cell pairs, multiplied by C(m*n-2, k-2). Manhattan
distance separates into row distance and column distance.
The row part is the sum of absolute row differences times
n*n, and the column part is the sum of absolute column
differences times m*m. The closed form for the sum of
absolute differences on a line of length L is
L*(L-1)*(L+1)/6. Compute the combination modulo 1e9+7.

UZ:
Har bir tartiblanmagan katak juftligi bir xil sondagi
joylashuvlarda uchraydi: qolgan k-2 dona boshqa kataklarga
joylashishi mumkin. Shuning uchun javob barcha katak
juftliklari bo'yicha Manhattan masofalari yig'indisini
C(m*n-2, k-2) ga ko'paytirishdir. Manhattan masofasi qator
masofasi va ustun masofasiga ajraladi. Qator qismi mutlaq
qator farqlari yig'indisini n*n ga, ustun qismi mutlaq
ustun farqlari yig'indisini m*m ga ko'paytiradi. L
uzunlikdagi chiziqda mutlaq farqlar yig'indisining yopiq
formulaci L*(L-1)*(L+1)/6. Kombinatsiyani 1e9+7 modulida
hisoblaymiz.
"""


class Solution:
    def distanceSum(self, m: int, n: int, k: int) -> int:
        MOD = 10**9 + 7
        N = m * n

        def pair_span(L):
            # sum of |i-j| over 0 <= i < j < L
            return L * (L - 1) * (L + 1) // 6

        dist = pair_span(m) * n * n + pair_span(n) * m * m

        # C(N-2, k-2)
        need = k - 2
        ways = 1
        if need:
            # compute C(N-2, need) mod
            top = N - 2
            if need > top - need:
                need = top - need
            num = 1
            den = 1
            for i in range(1, need + 1):
                num = num * (top - need + i) % MOD
                den = den * i % MOD
            ways = num * pow(den, MOD - 2, MOD) % MOD
        return dist % MOD * ways % MOD
