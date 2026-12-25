"""
3821. Find Nth Smallest Integer With K One Bits
https://leetcode.com/problems/find-nth-smallest-integer-with-k-one-bits/

Pattern: Combinatorics + bit greedy
Time: O(50 · k)  Space: O(1)
Nth positive integer with exactly k ones; answer < 2^50.

EN:
    Build bits high→low. At bit b, C(b, bits_left) numbers leave this bit 0.
    If n exceeds that, set bit 1, subtract the count, and spend one 1.
    math.comb handles the binomials.

UZ:
Yuqoridan pastga bit quramiz. Bit b da C(b, bits_left) son bitni 0 qoldiradi.
n undan katta bo'lsa bitni 1 qilib, hisobni ayiramiz va bitta 1 sarflaymiz.
Binomial uchun math.comb.
"""

from math import comb


class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        ans = 0
        bits_left = k
        for bit in range(49, -1, -1):
            if bits_left == 0:
                break
            cnt = comb(bit, bits_left) if bit >= bits_left else 0
            if n > cnt:
                ans |= 1 << bit
                n -= cnt
                bits_left -= 1
        return ans
