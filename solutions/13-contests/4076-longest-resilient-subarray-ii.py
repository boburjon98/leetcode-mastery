"""
4076. Longest Resilient Subarray II
https://leetcode.com/problems/longest-resilient-subarray-ii/

Pattern: Residue runs and the length congruence
Time: O(n)  Space: O(1)
Longest subarray where deleting any one element leaves a sum divisible
by k. n ≤ 1e5, so each equal-residue run is scanned once.

EN:
Deleting a_i leaves a sum divisible by k only when every element of the
subarray has the same residue r modulo k, and (length - 1) * r is also
divisible by k. Equal residues form contiguous runs. If r is 0, the
whole run works. Otherwise the length must be 1 modulo k / gcd(r, k).
Inside each run take the longest such length, and keep the best length
over all runs. Length 1 always works.

UZ:
a_i ni o'chirish yig'indini k ga bo'linadigan qoldirishi uchun
qatorchadagi har elementning k bo'yicha qoldig'i bir xil r bo'lishi va
(uzunlik - 1) * r ham k ga bo'linishi kerak. Teng qoldiqlar ketma-ket
run hosil qiladi. r 0 bo'lsa, butun run yaroqli. Aks holda uzunlik
k / gcd(r, k) bo'yicha 1 ga teng bo'lishi kerak. Har run ichida shunday
eng uzun qiymatni olamiz va barcha runlar orasidan eng kattasini
saqlaymiz. Uzunlik 1 doim yaroqli.
"""


class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        from math import gcd

        n = len(nums)
        best = 1
        i = 0
        while i < n:
            r = nums[i] % k
            j = i
            while j < n and nums[j] % k == r:
                j += 1
            length = j - i
            if r == 0:
                if length > best:
                    best = length
            else:
                m = k // gcd(r, k)
                # largest len <= length with len % m == 1
                cand = length - ((length - 1) % m)
                if cand > best:
                    best = cand
            i = j
        return best
