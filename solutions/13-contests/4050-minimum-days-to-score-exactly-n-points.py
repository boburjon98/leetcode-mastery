"""
4050. Minimum Days to Score Exactly N Points
https://leetcode.com/problems/minimum-days-to-score-exactly-n-points/

Pattern: Unbounded knapsack DP (triangular streaks)
Time: O(n √n)  Space: O(n)
A streak of m days scores T=m(m+1)/2; streaks need a skip between them.

EN:
    Precompute all triangular (T,m) with T≤n. DP[s] = min days to score
    exactly s. From score s, append a streak of m days: if s+T == n, cost
    +m (no trailing skip); else cost +m+1 for the separator skip.

UZ:
T≤n bo'lgan barcha uchburchak (T,m) larni oldindan hisoblaymiz. DP[s] —
aynan s ochko uchun min kun. s dan m kunlik streak qo'shamiz: s+T==n
bo'lsa +m (oxirgi skip yo'q); aks holda separator uchun +m+1.
"""


class Solution:
    def minDays(self, n: int) -> int:
        INF = 10**9
        streaks = []
        m = 1
        while True:
            T = m * (m + 1) // 2
            if T > n:
                break
            streaks.append((T, m))
            m += 1

        dp = [INF] * (n + 1)
        dp[0] = 0

        for s in range(n):
            ds = dp[s]
            if ds == INF:
                continue
            for T, m in streaks:
                ns = s + T
                if ns > n:
                    break
                if ns == n:
                    if ds + m < dp[n]:
                        dp[n] = ds + m
                else:
                    nd = ds + m + 1
                    if nd < dp[ns]:
                        dp[ns] = nd
        return dp[n]
