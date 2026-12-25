"""
3931. Check Adjacent Digit Differences
https://leetcode.com/problems/check-adjacent-digit-differences/

Pattern: Scan adjacent digit pairs
Time: O(n)  Space: O(1)
Return true when every pair of neighboring digits differs by at
most 2. 2 ≤ n ≤ 100.

EN:
Walk the string from the second character. Convert each
neighboring pair of digit characters to numbers and compare
their absolute difference with 2. The first pair that differs
by more than 2 makes the answer false. If every pair stays
within 2, the answer is true.

UZ:
Satrni ikkinchi belgidan boshlab yuramiz. Har bir qo'shni raqam
juftini songa aylantirib, ularning absolyut farqini 2 bilan
solishtiramiz. 2 dan katta farq qilgan birinchi juft javobni
false qiladi. Har bir juft 2 ichida qolsa, javob true.
"""


class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        for i in range(1, len(s)):
            if abs(ord(s[i]) - ord(s[i - 1])) > 2:
                return False
        return True
