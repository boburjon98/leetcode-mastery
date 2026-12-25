"""
4102. Count Valid Substrings I
https://leetcode.com/problems/count-valid-substrings-i/

Pattern: Complement / two pointers on forbidden starts
Time: O(n)  Space: O(n)
Valid ⇔ substring does not contain contiguous "abc".

EN:
    Total substrings = n(n+1)/2. Collect every start index of "abc".
    For each left endpoint L, find the first "abc" at p ≥ L; then
    endings ≥ p+2 are invalid. Subtract that count from total.

UZ:
Jami substringlar = n(n+1)/2. "abc" boshlanishlarini yig'amiz. Har bir
L uchun p ≥ L dagi birinchi "abc"; p+2 dan keyingi oxirlar yaroqsiz.
Jami dan ayiramiz.
"""


class Solution:
    def countValidSubstrings(self, s: str) -> int:
        n = len(s)
        total = n * (n + 1) // 2
        pos = [
            i
            for i in range(n - 2)
            if s[i] == "a" and s[i + 1] == "b" and s[i + 2] == "c"
        ]

        if not pos:
            return total

        invalid = 0
        j = 0
        for L in range(n):
            while j < len(pos) and pos[j] < L:
                j += 1
            if j < len(pos):
                p = pos[j]
                invalid += n - (p + 2)

        return total - invalid
