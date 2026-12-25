"""
4036. Lexicographically Largest String After Pair Transformations
https://leetcode.com/problems/lexicographically-largest-string-after-pair-transformations/

Pattern: Greedy / binary decomposition
Time: O(n)  Space: O(1) extra (answer excluded)
Letter 'a'+j is worth 2^j a's; take heaviest letters first.

EN:
    Merging two equal letters yields the next alphabet letter, so char
    'a'+j costs 2^j base a's. For each x, greedily emit as many 'z'
    (2^25) as possible, then for bits 24..0 append 'a'+b if that bit is
    set. Only 'z' can repeat; the result is lex-largest and valid.

UZ:
Ikki bir xil harf birlashib keyingi harfga aylanadi, demak 'a'+j —
2^j ta 'a'. Har bir x uchun avval imkon qadar ko'p 'z' (2^25), so'ng
24..0 bitlarida bit o'rnatilgan bo'lsa 'a'+b qo'shamiz. Faqat 'z'
takrorlanishi mumkin; natija eng katta leksikografik va yaroqli.
"""

from typing import List


class Solution:
    def largestString(self, nums: List[int]) -> List[str]:
        def one(x: int) -> str:
            zcnt = x >> 25
            rem = x & ((1 << 25) - 1)
            parts = ["z"] * zcnt
            for b in range(24, -1, -1):
                if (rem >> b) & 1:
                    parts.append(chr(ord("a") + b))
            return "".join(parts)

        return [one(x) for x in nums]
