"""
3677. Count Binary Palindromic Numbers
https://leetcode.com/problems/count-binary-palindromic-numbers/

Pattern: Count binary palindromes by bit length and prefix
Time: O(log n)  Space: O(log n)
Count k in [0, n] whose binary form, without leading zeros, is a
palindrome. n ≤ 1e15, so enumerating every k is impossible.

EN:
Treat 0 and 1 separately. Every longer binary palindrome is fixed by
its first half, and the leading bit must be 1. For each bit length
shorter than n, add 2^(half-1). For the same bit length as n, every
first half strictly smaller than n's prefix, and at least the smallest
half of that length, gives a palindrome below n. Then build the
palindrome from n's own prefix and add one more if that value is at
most n.

UZ:
0 va 1 ni alohida hisoblaymiz. Undan uzun har ikkilik palindrom
birinchi yarmi bilan aniqlanadi va bosh bit 1 bo'lishi shart. n dan
qisqa har bit uzunligi uchun 2^(half-1) qo'shamiz. n bilan bir xil
uzunlikda, n prefiksidan qat'iy kichik va shu uzunlikdagi eng kichik
yarmdan kam bo'lmagan har birinchi yarm n dan kichik palindrom beradi.
Keyin n ning o'z prefiksidan palindrom quramiz va u n dan katta
bo'lmasa yana bir qo'shamiz.
"""


class Solution:
    def countBinaryPalindromes(self, n: int) -> int:
        if n == 0:
            return 1
        if n == 1:
            return 2
        bits = bin(n)[2:]
        L = len(bits)
        # 0 and all palindromes with fewer bits
        ans = 2  # 0 and 1
        for length in range(2, L):
            half = (length + 1) // 2
            ans += 1 << (half - 1)
        # same length as n
        half = (L + 1) // 2
        prefix = bits[:half]
        # palindromes whose first half is strictly smaller than prefix
        # first bit fixed as 1, so free bits = half-1
        start = int(prefix, 2)
        base = 1 << (half - 1)
        ans += start - base
        # check the palindrome formed by n's own prefix
        pal = prefix + prefix[: L // 2][::-1]
        if int(pal, 2) <= n:
            ans += 1
        return ans
