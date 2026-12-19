"""
3950. Exactly One Consecutive Set Bits Pair
https://leetcode.com/problems/exactly-one-consecutive-set-bits-pair/

Pattern: Bit trick — adjacent AND + power-of-two
Time: O(1)  Space: O(1)

EN:
n & (n >> 1) lights a bit wherever two neighboring bits of n are both 1
(each adjacent "11" junction, including overlaps in longer runs). Exactly one
such junction ⇔ that mask is a positive power of two: x > 0 and x & (x-1) == 0.

UZ:
n & (n >> 1) qo'shni ikkala bit 1 bo'lgan joyda yonadi (har "11" tutashuvi,
uzun 1-zanjirlarda ham). Aynan bitta tutashuv ⇔ maska musbat 2 darajasi:
x > 0 va x & (x-1) == 0.
"""


class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        x = n & (n >> 1)
        return x > 0 and (x & (x - 1)) == 0
