"""
3750. Minimum Number of Flips to Reverse Binary String
https://leetcode.com/problems/minimum-number-of-flips-to-reverse-binary-string/

Pattern: Hamming distance between a binary string and its reverse
Time: O(log n)  Space: O(log n)
Flip bits of the binary form of n until it equals the reverse of
the original bits. n ≤ 1e9.

EN:
Write n in binary without leading zeros and reverse that string.
Each position where the two strings differ needs one flip, and a
matching position needs none. The number of differing positions is
the answer.

UZ:
n ni yetakchi nolsiz ikkilik ko'rinishda yozamiz va shu satrni
teskari qilamiz. Ikki satr farq qiladigan har bir pozitsiya bitta
aylantirishni talab qiladi, mos pozitsiya esa talab qilmaydi.
Farqli pozitsiyalar soni javobdir.
"""

class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:]
        r = s[::-1]
        return sum(a != b for a, b in zip(s, r))
