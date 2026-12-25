"""
4022. K-th Digit in Infinite String
https://leetcode.com/problems/k-th-digit-in-infinite-string/

Pattern: Digit-length groups + block parity math
Time: O(log k)  Space: O(1)
k ≤ 1e15 — cannot build the string.

EN:
Blocks of ten consecutive integers alternate direction (even ↑, odd ↓).
Skip whole digit-length bands (9·10^{l-1} numbers × l digits) until the
remaining offset lands in length l. Map offset → number as if increasing,
read the digit; if that digit is the units place of an odd decade, mirror
it (9 − digit) to account for reverse order.

UZ:
O'nta ketma-ket son bloklari yo'nalishni almashadi (juft ↑, toq ↓).
Raqam uzunligi guruhlarini (9·10^{l-1} × l) o'tkazib, qolgan offset l
uzunlikka tushguncha. Offset → sonni o'sish bo'yicha topamiz; toq o'nlik
ning birlik raqami bo'lsa — 9−digit (teskari tartib).
"""


class Solution:
    def kthDigit(self, k: int) -> int:
        def digit(x: int, i: int) -> int:
            r = 0
            for _ in range(i):
                x, r = divmod(x, 10)
            return r

        k -= 1
        base = l = 1
        while 9 * base * l <= k:
            k -= 9 * base * l
            base *= 10
            l += 1

        q, r = divmod(k, l)
        d = base + q
        result = digit(d, l - r)
        return result if r != l - 1 or (d // 10) % 2 == 0 else 9 - result
