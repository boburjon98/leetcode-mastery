"""
3399. Smallest Substring With Identical Characters II
https://leetcode.com/problems/smallest-substring-with-identical-characters-ii/

Pattern: Binary search the longest identical run
Time: O(n log n)  Space: O(1)
Flip at most numOps bits of a binary string so the longest
run of identical characters is as short as possible.
n ≤ 1e5.

EN:
The answer is the smallest limit such that some sequence of
at most numOps flips makes every identical run at most that
long. That feasibility is monotone, so binary search the
limit. For limit 1 the string must alternate, so count the
flips needed for 0101... and for 1010... and keep the
smaller count. For a larger limit, each run of length L
needs L // (limit + 1) flips: split the run by flipping one
character after every limit kept characters. Sum those
flips over the runs and accept the limit when the sum is at
most numOps.

UZ:
Javob shunday eng kichik chegaraki, ko'pi bilan numOps
ag'darish har bir bir xil belgilardan iborat bo'lakni shu
chegaradan uzun qilmaydi. Bu shart monoton, shuning uchun
chegarani ikkilik qidiruv bilan topamiz. Chegara 1 bo'lsa,
satr navbatma-navbat bo'lishi kerak, shuning uchun 0101...
va 1010... uchun kerakli ag'darishlarni sanab, kichigini
olamiz. Kattaroq chegarada uzunligi L bo'lgan bo'lak
L // (limit + 1) ag'darish talab qiladi: har limit ta
saqlangan belgidan keyin bittasini ag'darib bo'lakni
ajratamiz. Shu ag'darishlarni barcha bo'laklar bo'yicha
qo'shamiz va yig'indi numOps dan oshmasa chegarani qabul
qilamiz.
"""


class Solution:
    def minLength(self, s: str, numOps: int) -> int:
        n = len(s)

        def flips_for(limit: int) -> int:
            if limit == 1:
                a = b = 0
                for i, ch in enumerate(s):
                    want_a = "0" if i % 2 == 0 else "1"
                    want_b = "1" if i % 2 == 0 else "0"
                    a += ch != want_a
                    b += ch != want_b
                return min(a, b)
            flips = 0
            i = 0
            while i < n:
                j = i
                while j < n and s[j] == s[i]:
                    j += 1
                flips += (j - i) // (limit + 1)
                i = j
            return flips

        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if flips_for(mid) <= numOps:
                hi = mid
            else:
                lo = mid + 1
        return lo
