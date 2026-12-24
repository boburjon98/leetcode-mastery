"""
3303. Find the Occurrence of First Almost Equal Substring
https://leetcode.com/problems/find-the-occurrence-of-first-almost-equal-substring/

Pattern: Z-function prefix and suffix matches around one mismatch
Time: O(n)  Space: O(n)
Find the earliest window of pattern length that differs from
pattern in at most one position. s length ≤ 1e5.

EN:
A window is almost equal when at most one character differs.
Compute the Z-array of pattern plus a separator plus s. That
gives, for each start, how many leading characters match.
Compute the same on the reversed strings to get how many
trailing characters match. If the prefix match already covers
the whole pattern, the window is exact. Otherwise the prefix
match stops at the first mismatch, and the window is almost
equal exactly when the prefix match plus the suffix match is at
least the pattern length minus one. Return the first such start.

UZ:
Oyna ko'pi bilan bitta belgi farq qilsa deyarli teng. Pattern,
ajratkich va s ning Z-massivini hisoblaymiz. Bu har bir
boshlanish uchun nechta bosh belgi mos kelishini beradi.
Teskari satrlarda ham xuddi shuni hisoblab, nechta oxirgi belgi
mos kelishini olamiz. Prefiks mosligi butun patternni qoplasa,
oyna aniq teng. Aks holda prefiks mosligi birinchi farqda
to'xtaydi va oyna prefiks mosligi bilan suffiks mosligi
pattern uzunligidan bir kamidan kam bo'lmagandagina deyarli
teng. Shunday birinchi boshlanishni qaytaramiz.
"""


class Solution:
    def minStartingIndex(self, s: str, pattern: str) -> int:
        n, m = len(s), len(pattern)

        def zfunc(t):
            z = [0] * len(t)
            l = r = 0
            for i in range(1, len(t)):
                if i <= r:
                    z[i] = min(r - i + 1, z[i - l])
                while i + z[i] < len(t) and t[z[i]] == t[i + z[i]]:
                    z[i] += 1
                if i + z[i] - 1 > r:
                    l, r = i, i + z[i] - 1
            return z

        pref = zfunc(pattern + '{' + s)
        rev_s = s[::-1]
        rev_p = pattern[::-1]
        suff = zfunc(rev_p + '{' + rev_s)
        for i in range(n - m + 1):
            left = min(m, pref[m + 1 + i])
            if left == m:
                return i
            right = min(m, suff[m + 1 + (n - i - m)])
            if left + right >= m - 1:
                return i
        return -1
