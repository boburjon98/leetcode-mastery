"""
4119. Minimum Set Bits in a Valid Integer
https://leetcode.com/problems/minimum-set-bits-in-a-valid-integer/

Pattern: Sliding-window ANDs + SOS DP (complement)
Time: O((n + 2^B) * B)  Space: O(2^B)
B = bit_length(max(nums)) <= 17

EN:
For every length-k window, compute the bitwise AND xi (bit is 1 iff it is set
in all k elements). y is valid iff y hits every xi. Equivalently, for the
complement z of y inside [0, 2^B), no xi is a subset of z. Mark all xi, run
SOS DP so f[s] means "some xi ⊆ s", then maximize popcount(z) with f[z]=False;
answer is B - that max (or -1 if none / some xi=0).

UZ:
Har k uzunlikdagi oynaning AND i xi (bit 1 — barcha k elementda yoqilgan).
y yaroqli — har xi bilan kesishsa. Yoki: y ning [0, 2^B) ichidagi to'ldiruvchisi
z da hech qaysi xi ⊆ z bo'lmasin. Barcha xi ni belgilab, SOS DP bilan
f[s] = "biror xi ⊆ s" qilamiz; f[z]=False bo'lgan eng katta popcount(z) ni
topamiz; javob B - shu (yo'q / xi=0 bo'lsa -1).
"""

from math import inf
from typing import List


class Solution:
    def minSetBits(self, nums: List[int], k: int) -> int:
        B = max(nums).bit_length()
        U = 1 << B
        f = [False] * U
        cnt = [0] * B

        for right, v in enumerate(nums):
            for b in range(B):
                if (v >> b) & 1:
                    cnt[b] += 1
            left = right - k + 1
            if left < 0:
                continue
            x = 0
            for b in range(B):
                if cnt[b] == k:
                    x |= 1 << b
            f[x] = True
            u = nums[left]
            for b in range(B):
                if (u >> b) & 1:
                    cnt[b] -= 1

        for b in range(B):
            s = 0
            while s < U:
                s |= 1 << b
                f[s] = f[s] or f[s ^ (1 << b)]
                s += 1

        mx = -inf
        for z in range(U):
            if not f[z]:
                mx = max(mx, z.bit_count())
        return -1 if mx < 0 else B - int(mx)
