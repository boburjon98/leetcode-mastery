"""
3768. Minimum Inversion Count in Subarrays of Fixed Length
https://leetcode.com/problems/minimum-inversion-count-in-subarrays-of-fixed-length/

Pattern: Sliding window + Fenwick inversions
Time: O(n log n)  Space: O(n)
Minimum inversion count among subarrays of length k. n ≤ 1e5, values ≤ 1e9.

EN:
Compress values to ranks and keep a Fenwick tree of the current window.
The first window is filled left to right: each new value adds the number
of earlier window values strictly greater than it. Slide by one: remove
the left value and subtract how many remaining values are strictly
smaller (those were inversions with the outgoing left index); then add
the incoming right value and add how many current values are strictly
greater. Track the minimum window inversion count. k = 1 always returns 0.

UZ:
Qiymatlarni ranklarga siqib, joriy oyna uchun Fenwick daraxtini saqlaymiz.
Birinchi oyna chapdan o'ngga to'ldiriladi: har yangi qiymat undan qat'iy
katta oldingi oyna qiymatlari sonini qo'shadi. Bir qadam siljishda chap
qiymat chiqadi va qolgan undan kichiklar soni ayiriladi; keyin o'ngdagi
yangi qiymat kiradi va undan kattalar soni qo'shiladi. Eng kichik inversiya
sonini saqlaymiz. k = 1 da javob doim 0.
"""

from typing import List


class Fenwick:
    def __init__(self, n: int):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i: int, v: int) -> None:
        i += 1
        while i <= self.n:
            self.bit[i] += v
            i += i & -i

    def query(self, i: int) -> int:
        if i < 0:
            return 0
        i += 1
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s


class Solution:
    def minInversionCount(self, nums: List[int], k: int) -> int:
        vals = sorted(set(nums))
        rank = {v: i for i, v in enumerate(vals)}
        comp = [rank[x] for x in nums]
        m = len(vals)
        bit = Fenwick(m)
        inv = 0
        for i in range(k):
            x = comp[i]
            inv += i - bit.query(x)
            bit.add(x, 1)
        best = inv
        for i in range(k, len(nums)):
            out = comp[i - k]
            inv -= bit.query(out - 1)
            bit.add(out, -1)
            inn = comp[i]
            inv += (k - 1) - bit.query(inn)
            bit.add(inn, 1)
            if inv < best:
                best = inv
        return best
