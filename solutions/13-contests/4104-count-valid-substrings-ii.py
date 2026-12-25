"""
4104. Count Valid Substrings II
https://leetcode.com/problems/count-valid-substrings-ii/

Pattern: Next-occurrence scan for the earliest abc subsequence
Time: O(n)  Space: O(n)
Count substrings of a string over a, b, c that do not contain "abc"
as a subsequence. n ≤ 1e5, so every start must be handled in linear
work after one backward pass.

EN:
Build, for every index, the next position of a, b, and c at or after
that index. For a left end l, find the first a at or after l, then the
first b after that a, then the first c after that b. That c is the
earliest index where a substring starting at l first contains "abc".
Every right end before that c is valid, so add c - l. If no such c
exists, every substring that starts at l is valid, so add n - l.

UZ:
Har indeks uchun shu indeksdan keyingi a, b va c joylarini quramiz.
Chap chegara l uchun l dan keyingi birinchi a ni, undan keyingi
birinchi b ni, undan keyingi birinchi c ni topamiz. Shu c — l dan
boshlangan qatorcha "abc" ni birinchi marta o'z ichiga oladigan eng
erta indeks. Undan oldingi har o'ng chegara yaroqli, shuning uchun
c - l qo'shamiz. Bunday c bo'lmasa, l dan boshlangan har qatorcha
yaroqli, shuning uchun n - l qo'shamiz.
"""


class Solution:
    def countValidSubstrings(self, s: str) -> int:
        n = len(s)
        nxt = [[n] * 3 for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            nxt[i][0] = nxt[i + 1][0]
            nxt[i][1] = nxt[i + 1][1]
            nxt[i][2] = nxt[i + 1][2]
            nxt[i][ord(s[i]) - 97] = i
        ans = 0
        for l in range(n):
            a = nxt[l][0]
            if a < n:
                b = nxt[a + 1][1]
                if b < n:
                    c = nxt[b + 1][2]
                    if c < n:
                        ans += c - l
                        continue
            ans += n - l
        return ans
