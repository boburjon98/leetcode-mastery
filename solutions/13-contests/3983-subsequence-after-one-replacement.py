"""
3983. Subsequence After One Replacement
https://leetcode.com/problems/subsequence-after-one-replacement/

Pattern: Two pointers / prefix-suffix match positions
Time: O(|s|+|t|)  Space: O(|s|)
At most one char of s may be rewritten to any letter.

EN:
    Build L[i] = earliest t-index matching s[:i] as a subsequence (or −1),
    and R[i] = latest t-index matching s[i:] from the right. If s already
    matches fully, true. Else for each replace index i, need L[i] and
    R[i+1] both valid with L[i] < R[i+1] (a free slot for the rewritten char).

UZ:
L[i] — s[:i] ni subsequence sifatida eng erta t-indeks (−1 bo'lishi mumkin),
R[i] — s[i:] ni o'ngdan eng kech indeks. To'liq mos kelsa true. Aks holda
har bir almashtirish i uchun L[i] va R[i+1] valid va L[i] < R[i+1] bo'lishi
kerak (qayta yozilgan belgi uchun bo'sh joy).
"""


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        L = [0] * (n + 1)
        j = 0
        matched = True
        for i in range(n):
            if not matched:
                L[i + 1] = -1
                continue
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                matched = False
                L[i + 1] = -1
            else:
                L[i + 1] = j
                j += 1
        if matched:
            return True

        R = [-1] * (n + 1)
        R[n] = m
        j = m - 1
        matched = True
        for i in range(n - 1, -1, -1):
            if not matched:
                R[i] = -1
                continue
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                matched = False
                R[i] = -1
            else:
                R[i] = j
                j -= 1

        for i in range(n):
            left, right = L[i], R[i + 1]
            if left != -1 and right != -1 and left < right:
                return True
        return False
