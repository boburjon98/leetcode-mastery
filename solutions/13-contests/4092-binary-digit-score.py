"""
4092. Binary Digit Score
https://leetcode.com/problems/binary-digit-score/

Pattern: Compare set-bit counts
Time: O(1)  Space: O(1)
Score two integers from the number of 1 bits in each. 1 ≤ a, b ≤ 100.

EN:
Count the set bits of a and of b. If a has at least as many
set bits as b, the score is the product of the two counts.
Otherwise the score is the integer quotient of b's count
divided by a's count.

UZ:
a va b ning o'rnatilgan bitlarini sanaymiz. a da b dagidan
kam bo'lmagan o'rnatilgan bit bo'lsa, ball ikkala sanoqning
ko'paytmasi. Aks holda ball b sanoqini a sanoqiga butun
bo'lishdan chiqqan qism.
"""


class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        s1 = a.bit_count()
        s2 = b.bit_count()
        if s1 >= s2:
            return s1 * s2
        return s2 // s1
