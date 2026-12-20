"""
3844. Longest Almost-Palindromic Substring
https://leetcode.com/problems/longest-almost-palindromic-substring/

Pattern: Expand palindrome centers, then spend one deletion
Time: O(n^2)  Space: O(1)
A substring is almost-palindromic if deleting exactly one character
makes it a palindrome. n ≤ 2500.

EN:
Every length-2 substring already qualifies, so the answer starts at 2.
Expand every odd and even center to the longest palindrome. The
characters just outside that palindrome are the first mismatch. The
almost-palindrome can delete the left outer character, delete the
right outer character, or delete one mismatch and keep expanding
through the other side. After that extra expansion, the covered
range is the almost-palindromic substring. Keep the longest length.

UZ:
Har bir 2 uzunlikdagi qism satr allaqachon mos keladi, shuning uchun
javob 2 dan boshlanadi. Har bir toq va juft markazni eng uzun
palindromgacha kengaytiramiz. Shu palindromdan tashqaridagi belgilar
birinchi nomuvofiqlikdir. Deyarli palindrom chap tashqi belgini,
o'ng tashqi belgini o'chirishi, yoki bitta nomuvofiqlikni o'chirib
boshqa tomondan kengayishda davom etishi mumkin. Shu qo'shimcha
kengayishdan keyin qamrab olingan oraliq deyarli palindrom qism
satrdir. Eng uzun uzunlikni saqlaymiz.
"""


class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        best = 2 if n >= 2 else n

        def expand(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return l, r

        def consider(l, r):
            nonlocal best
            # s[l+1..r-1] is a palindrome (possibly empty). l and r are first mismatches or bounds
            # remove one outer mismatching char
            if l >= 0 and r - 1 <= n:
                # substring s[l..r-1], remove s[l]
                if r - 1 < n and l < r:
                    best = max(best, (r - 1) - l + 1)
            if r < n and r - l <= n:
                if l + 1 >= 0 and l < r:
                    best = max(best, r - (l + 1) + 1)
            # skip left mismatch and keep expanding
            if l - 1 >= 0 and r < n:
                l2, r2 = expand(l - 1, r)
                best = max(best, (r2 - 1) - (l2 + 1) + 1)
            # skip right mismatch
            if l >= 0 and r + 1 < n:
                l2, r2 = expand(l, r + 1)
                best = max(best, (r2 - 1) - (l2 + 1) + 1)

        for c in range(n):
            l, r = expand(c, c)
            consider(l, r)
            l, r = expand(c, c + 1)
            consider(l, r)
        return best
