"""
3501. Maximize Active Section with Trade II
https://leetcode.com/problems/maximize-active-section-with-trade-ii/

Pattern: One-runs, clipped zero wings, and a sparse-table range max
Time: O(n + q log n)  Space: O(n log n)
For each query substring, at most one trade may flip a
1-block surrounded by 0s to 0s and then a 0-block surrounded
by 1s to 1s. The substring is treated as if a 1 were written
on both ends. Return the active count in the whole string
after the best trade. n, q ≤ 1e5.

EN:
Collect every contiguous block of 1s. A trade can use a block
only when that block lies strictly inside the query, because
the added end 1s keep an edge block from being surrounded by
0s. Flipping such a block and then filling the merged zeros
increases the active count by the zeros immediately to its
left and right, clipped to the query. Only the first and last
usable blocks can lose zeros to the query ends; every block
between them keeps its full zero wings. A sparse table answers
that middle maximum, and each query adds the best gain to the
total number of 1s. If the string has no 1s, every answer is 0.

UZ:
Har bir uzluksiz 1 blokini yig'amiz. Savdo blokdan faqat u
so'rov ichida qat'iy joylashganda foydalana oladi, chunki
qo'shilgan chekka 1 lar chetdagi blokni 0 lar bilan o'ralgan
qoldirmaydi. Bunday blokni ag'darib, keyin birlashgan nollarni
to'ldirish faol sonni chap va o'ngdagi, so'rovga qisilgan
nollar miqdoriga oshiradi. Faqat birinchi va oxirgi yaroqli
blok so'rov chetida nollarini yo'qotishi mumkin; ular
orasidagi har bir blok to'liq nol qanotini saqlaydi. Siyrak
jadval shu o'rta maksimumni beradi va har bir so'rov eng yaxshi
o'sishni jami 1 lar soniga qo'shadi. Satrda 1 bo'lmasa, har
bir javob 0.
"""

import bisect
from typing import List


class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        ones = s.count("1")
        runs = []
        i = 0
        while i < n:
            if s[i] == "1":
                j = i
                while j < n and s[j] == "1":
                    j += 1
                runs.append((i, j - 1))
                i = j
            else:
                i += 1
        m = len(runs)
        if m == 0:
            return [0] * len(queries)

        L = [0] * m
        R = [0] * m
        ZL = [0] * m
        ZR = [0] * m
        full = [0] * m
        for k, (a, b) in enumerate(runs):
            L[k], R[k] = a, b
            zl = a - 1
            while zl >= 0 and s[zl] == "0":
                zl -= 1
            ZL[k] = zl + 1
            zr = b + 1
            while zr < n and s[zr] == "0":
                zr += 1
            ZR[k] = zr - 1
            full[k] = (a - ZL[k]) + (ZR[k] - b)

        log = [0] * (m + 1)
        for k in range(2, m + 1):
            log[k] = log[k // 2] + 1
        st = [full[:]]
        j = 1
        while (1 << j) <= m:
            prev = st[-1]
            span = 1 << (j - 1)
            st.append([max(prev[i], prev[i + span]) for i in range(m - (1 << j) + 1)])
            j += 1

        def rmq(lo, hi):
            if lo > hi:
                return 0
            k = log[hi - lo + 1]
            return max(st[k][lo], st[k][hi - (1 << k) + 1])

        ans = []
        for l, r in queries:
            i = bisect.bisect_right(L, l)
            jdx = bisect.bisect_left(R, r) - 1
            if i > jdx:
                ans.append(ones)
                continue

            def gain(k):
                return (L[k] - max(l, ZL[k])) + (min(r, ZR[k]) - R[k])

            best = max(gain(i), gain(jdx))
            if i + 1 <= jdx - 1:
                best = max(best, rmq(i + 1, jdx - 1))
            ans.append(ones + best)
        return ans
