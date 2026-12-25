"""
3579. Minimum Steps to Convert String with Operations
https://leetcode.com/problems/minimum-steps-to-convert-string-with-operations/

Pattern: Prefix DP over substring reverse, swaps, and replacements
Time: O(n^3)  Space: O(n)
Split word1 into contiguous pieces. Each piece may be reversed once,
and mismatched letters can be fixed by swaps or replacements. Return
the minimum operations. n ≤ 100.

EN:
Dynamic programming stores the cheapest way to convert the first r
characters. The last piece starts at some index l. Converting that
piece without a reverse counts mismatches, then cancels every pair
of opposite mismatches with one swap; each leftover mismatch needs a
replacement. A piece longer than one character may also be reversed
first, which costs one extra operation and uses the reversed letters.
The best piece cost is added to the answer for the prefix before l.

UZ:
Dinamik dasturlash birinchi r ta belgini aylantirishning eng arzon
yo'lini saqlaydi. Oxirgi bo'lak l indeksidan boshlanadi. Bu bo'lakni
teskari qilmasdan aylantirish mos kelmagan belgilarni sanaydi, keyin
qarama-qarshi mos kelmaslik juftlarini bitta almashtirish bilan
bekor qiladi; qolgan har bir mos kelmaslik almashtirish talab
qiladi. Uzunligi birdan katta bo'lak avval teskari qilinishi ham
mumkin, bu bitta qo'shimcha amal va teskari harflardan foydalanadi.
Eng yaxshi bo'lak narxi l dan oldingi prefiks javobiga qo'shiladi.
"""


class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        n = len(word1)

        def cost(l: int, r: int, rev: bool) -> int:
            length = r - l
            mism = 0
            cnt = [[0] * 26 for _ in range(26)]
            for i in range(length):
                a = word1[r - 1 - i] if rev else word1[l + i]
                b = word2[l + i]
                if a != b:
                    mism += 1
                    cnt[ord(a) - 97][ord(b) - 97] += 1
            pairs = 0
            for x in range(26):
                for y in range(x + 1, 26):
                    pairs += min(cnt[x][y], cnt[y][x])
            return mism - pairs + (1 if rev else 0)

        inf = 10**9
        dp = [inf] * (n + 1)
        dp[0] = 0
        for r in range(1, n + 1):
            for l in range(r):
                best = cost(l, r, False)
                if r - l > 1:
                    best = min(best, cost(l, r, True))
                val = dp[l] + best
                if val < dp[r]:
                    dp[r] = val
        return dp[n]
