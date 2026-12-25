"""
4016. Maximum Area of Two Non-Overlapping Square Submatrices
https://leetcode.com/problems/maximum-area-of-two-non-overlapping-square-submatrices/

Pattern: Largest-square DP + binary search on side length
Time: O(mn log min(m,n))  Space: O(mn)

EN:
    Both squares share side k; return k² (or 0). dp[i][j] = largest all-1s
    square with top-left (i,j). Binary-search the largest k such that at least
    two top-lefts with dp ≥ k exist and their bounding box spans ≥ k in a row
    or column (so two k×k squares can be placed without overlap).

UZ:
Ikkala kvadrat bir xil tomon k; javob k² (yoki 0). dp[i][j] = (i,j) yuqori-
chap burchakli eng katta 1-lar kvadrati. Eng katta k ni binary search: kamida
ikki ta top-left dp ≥ k va ularning bounding boxi qator yoki ustunda ≥ k
cho'zilsa — ikkita k×k overlap qilmasdan joylashadi.
"""

from typing import List


class Solution:
    def maxArea(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        dp = [[0] * n for _ in range(m)]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if mat[i][j] == 0:
                    dp[i][j] = 0
                elif i + 1 < m and j + 1 < n:
                    dp[i][j] = 1 + min(
                        dp[i + 1][j], dp[i][j + 1], dp[i + 1][j + 1]
                    )
                else:
                    dp[i][j] = 1

        def ok(k: int) -> bool:
            minr, maxr = m, -1
            minc, maxc = n, -1
            cnt = 0
            for i in range(m - k + 1):
                for j in range(n - k + 1):
                    if dp[i][j] >= k:
                        cnt += 1
                        if i < minr:
                            minr = i
                        if i > maxr:
                            maxr = i
                        if j < minc:
                            minc = j
                        if j > maxc:
                            maxc = j
            if cnt < 2:
                return False
            return maxr - minr >= k or maxc - minc >= k

        lo, hi = 0, min(m, n)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo * lo
