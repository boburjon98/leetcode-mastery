"""
3884. First Matching Character From Both Ends
https://leetcode.com/problems/first-matching-character-from-both-ends/

Pattern: Scan indices against the mirrored position
Time: O(n)  Space: O(1)
Return the smallest index i with s[i] == s[n-i-1], or -1.
n ≤ 100.

EN:
Walk indices from the left. At each index, compare the character
with the character the same distance from the right end. The
first match is the smallest valid index. If the scan finishes
with no match, return -1. The middle of an odd-length string
matches itself.

UZ:
Indekslarni chapdan yuramiz. Har bir indeksda belgini o'ng
uchdan xuddi shu masofadagi belgi bilan solishtiramiz. Birinchi
moslik eng kichik yaroqli indeks. Moslik topilmasa -1 qaytaramiz.
Toq uzunlikdagi satrning o'rtasi o'ziga mos keladi.
"""


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
