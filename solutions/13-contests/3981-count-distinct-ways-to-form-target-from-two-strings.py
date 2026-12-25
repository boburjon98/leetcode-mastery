"""
3981. Count Distinct Ways to Form Target from Two Strings
https://leetcode.com/problems/count-distinct-ways-to-form-target-from-two-strings/

Pattern: 2D DP + prefix sums (interleave two subsequences)
Time: O(|w1|·|w2|·|t|)  Space: O(|w1|·|w2|)
Count ways to form target using ≥1 char from each word, indices strictly increasing.

EN:
    dp[i][j] = ways after consuming target so the next unused indices are i/j.
    For each target char, prefix-sum rows/cols so a match at p (resp. q) can
    jump from any earlier unused index. Subtract subsequence counts that use
    only one word. Answer modulo 10^9+7.

UZ:
dp[i][j] — target prefiksi yig'ilgach keyingi ishlatilmagan indekslar i/j.
Har target belgisi uchun qator/ustun prefiks yig'indisi: mos p (yoki q)
oldingi istalgan indeksdan sakrashi mumkin. Faqat bitta so'zdan olingan
ketma-ketliklarni ayiramiz. Javob 10^9+7 modulida.
"""


MOD = 10**9 + 7


class Solution:
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        n, m, tlen = len(word1), len(word2), len(target)
        # dp[i][j]: ways so next unused index in word1/word2 is i/j
        dp = [[0] * (m + 1) for _ in range(n + 1)]
        dp[0][0] = 1
        for k in range(tlen):
            ch = target[k]
            pref_i = [[0] * (m + 1) for _ in range(n + 1)]
            pref_j = [[0] * (m + 1) for _ in range(n + 1)]
            for i in range(n + 1):
                s = 0
                for j in range(m + 1):
                    s = (s + dp[i][j]) % MOD
                    pref_j[i][j] = s
            for j in range(m + 1):
                s = 0
                for i in range(n + 1):
                    s = (s + dp[i][j]) % MOD
                    pref_i[i][j] = s
            ndp = [[0] * (m + 1) for _ in range(n + 1)]
            for p in range(n):
                if word1[p] == ch:
                    for j in range(m + 1):
                        ndp[p + 1][j] = (ndp[p + 1][j] + pref_i[p][j]) % MOD
            for q in range(m):
                if word2[q] == ch:
                    for i in range(n + 1):
                        ndp[i][q + 1] = (ndp[i][q + 1] + pref_j[i][q]) % MOD
            dp = ndp
        total = sum(sum(row) for row in dp) % MOD

        def subseq_count(word: str, target: str) -> int:
            dp2 = [0] * (len(target) + 1)
            dp2[0] = 1
            for c in word:
                for k in range(len(target) - 1, -1, -1):
                    if target[k] == c:
                        dp2[k + 1] = (dp2[k + 1] + dp2[k]) % MOD
            return dp2[len(target)]

        return (
            total - subseq_count(word1, target) - subseq_count(word2, target)
        ) % MOD
