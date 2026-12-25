"""
3504. Longest Palindrome After Substring Concatenation II
https://leetcode.com/problems/longest-palindrome-after-substring-concatenation-ii/

Pattern: Palindrome bounds plus outer-match DP
Time: O(n^2 + m^2 + nm)  Space: O(nm)
Take a substring of s and a substring of t, concatenate them in
that order, and return the longest palindrome length. Either
substring may be empty. n, m ≤ 1000.

EN:
A palindrome taken from s alone or from t alone is always
allowed, so first record the longest palindrome that starts at
each index of s and the longest palindrome that ends at each
index of t. Then match the two strings from the outside. State
(i, j) is the longest palindrome that starts at s[i] and ends at
t[j]. If those characters differ, the best choice is one of the
precomputed single-string palindromes. If they match, the inside
can be the same state one step inward, or a palindrome that
finishes inside s or inside t. The answer is the largest value
over every start in s and every end in t.

UZ:
Faqat s dan yoki faqat t dan olingan palindrom har doim mumkin,
shuning uchun avval s ning har bir indeksidan boshlanadigan eng
uzun palindromni va t ning har bir indeksida tugaydigan eng uzun
palindromni yozamiz. Keyin ikkala satrni tashqaridan moslaymiz.
(i, j) holati s[i] dan boshlanib t[j] da tugaydigan eng uzun
palindrom. Belgilar farq qilsa, eng yaxshi tanlov oldindan
hisoblangan bitta satr palindromlaridan biri. Ular mos kelsa,
ichki qism bir qadam ichkaridagi xuddi shu holat, yoki s ichida
yoki t ichida tugaydigan palindrom bo'lishi mumkin. Javob s dagi
har bir boshlanish va t dagi har bir tugash bo'yicha eng katta
qiymat.
"""


class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        n, m = len(s), len(t)

        def pal_starts(a):
            N = len(a)
            best = [0] * N
            for c in range(N):
                l = r = c
                while l >= 0 and r < N and a[l] == a[r]:
                    if r - l + 1 > best[l]:
                        best[l] = r - l + 1
                    l -= 1
                    r += 1
                l, r = c, c + 1
                while l >= 0 and r < N and a[l] == a[r]:
                    if r - l + 1 > best[l]:
                        best[l] = r - l + 1
                    l -= 1
                    r += 1
            return best

        def pal_ends(a):
            N = len(a)
            best = [0] * N
            for c in range(N):
                l = r = c
                while l >= 0 and r < N and a[l] == a[r]:
                    if r - l + 1 > best[r]:
                        best[r] = r - l + 1
                    l -= 1
                    r += 1
                l, r = c, c + 1
                while l >= 0 and r < N and a[l] == a[r]:
                    if r - l + 1 > best[r]:
                        best[r] = r - l + 1
                    l -= 1
                    r += 1
            return best

        starts = pal_starts(s)
        ends = pal_ends(t)
        dp = [[0] * m for _ in range(n)]
        best = max(max(starts), max(ends))
        for i in range(n - 1, -1, -1):
            for j in range(m):
                if s[i] != t[j]:
                    val = starts[i] if starts[i] > ends[j] else ends[j]
                else:
                    if i + 1 < n and j - 1 >= 0:
                        inner = dp[i + 1][j - 1]
                    elif i + 1 < n:
                        inner = starts[i + 1]
                    elif j - 1 >= 0:
                        inner = ends[j - 1]
                    else:
                        inner = 0
                    val = 2 + inner
                    if starts[i] > val:
                        val = starts[i]
                    if ends[j] > val:
                        val = ends[j]
                dp[i][j] = val
                if val > best:
                    best = val
        return best
