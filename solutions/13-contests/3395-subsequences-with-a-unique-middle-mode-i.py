"""
3395. Subsequences with a Unique Middle Mode I
https://leetcode.com/problems/subsequences-with-a-unique-middle-mode-i/

Pattern: Count length-5 subsequences by middle frequency
Time: O(n * u)  Space: O(n * u)
Count subsequences of length 5 whose middle value is the
unique mode, then return that count modulo 1e9+7.
n ≤ 1000, u is the number of distinct values.

EN:
Compress the values and build prefix counts. Fix each
index that can be the middle of a length-5 subsequence,
and let x be its value. Choose two indices on the left
and two on the right. If x appears at least three times
in the five chosen values, the other values appear at
most twice, so x is already the unique mode. If x appears
exactly twice, the other three chosen values must all be
different from each other and from x; otherwise some
other value ties or beats x. Count those cases with the
left and right frequencies, and add the counts modulo
1e9+7.

UZ:
Qiymatlarni siqamiz va prefiks sanoqlarini quramiz.
Uzunligi 5 bo'lgan qismketma-ketlikning o'rtasi bo'la
oladigan har bir indeksni belgilaymiz va uning qiymati x
bo'lsin. Chapdan ikkita va o'ngdan ikkita indeks
tanlaymiz. Agar tanlangan beshta qiymatda x kamida uch
marta uchrasa, boshqa qiymatlar ko'pi bilan ikki marta
uchraydi, shuning uchun x allaqachon yagona moda. Agar x
aynan ikki marta uchrasa, qolgan uchta qiymat bir-biridan
va x dan farq qilishi kerak; aks holda boshqa qiymat x
bilan tenglashadi yoki undan oshadi. Shu holatlarni chap
va o'ng chastotalar bilan sanaymiz va yig'indini 1e9+7
modulida qaytaramiz.
"""

from typing import List


class Solution:
    def subsequencesWithMiddleMode(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        vals = {v: i for i, v in enumerate(sorted(set(nums)))}
        a = [vals[v] for v in nums]
        u = len(vals)

        def c2(x: int) -> int:
            return x * (x - 1) // 2

        pref = [[0] * u for _ in range(n + 1)]
        for i in range(n):
            pref[i + 1] = pref[i][:]
            pref[i + 1][a[i]] += 1
        total = pref[n]
        ans = 0
        for mid in range(2, n - 2):
            x = a[mid]
            left = pref[mid]
            right = [total[v] - pref[mid + 1][v] for v in range(u)]
            lx, rx = left[x], right[x]
            ln = mid - lx
            rn = (n - mid - 1) - rx

            ans = (ans + c2(lx) * c2(rx)) % MOD
            ans = (ans + c2(lx) * rx * rn) % MOD
            ans = (ans + lx * ln * c2(rx)) % MOD
            ans = (ans + c2(lx) * c2(rn)) % MOD
            ans = (ans + c2(rx) * c2(ln)) % MOD
            ans = (ans + lx * rx * ln * rn) % MOD

            def distinct_triples(side_one, one_cnt, side_two, two_total):
                cross_non = sum(
                    side_one[v] * side_two[v] for v in range(u) if v != x
                )
                ordered = 0
                for b in range(u):
                    if b == x or side_two[b] == 0:
                        continue
                    sum_rc = two_total - side_two[b]
                    sum_rc_lc = cross_non - side_two[b] * side_one[b]
                    ordered += side_two[b] * (
                        (one_cnt - side_one[b]) * sum_rc - sum_rc_lc
                    )
                return ordered // 2

            ans = (ans + lx * distinct_triples(left, ln, right, rn)) % MOD
            ans = (ans + rx * distinct_triples(right, rn, left, ln)) % MOD
        return ans
