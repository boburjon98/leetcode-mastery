"""
3989. Maximum Consistent Columns in a Grid
https://leetcode.com/problems/maximum-consistent-columns-in-a-grid/

Pattern: Longest chain of pairwise-adjacent compatible columns
Time: O(n^2 * m)  Space: O(n)
Keep a non-empty ordered subset of columns so that every
row's neighboring kept cells differ by at most limit.
Return the largest number of columns that can remain.
m, n ≤ 250.

EN:
Two columns are compatible when every row differs by at
most limit. A kept sequence is consistent exactly when
each kept column is compatible with the previous kept
column, so the problem is a longest increasing chain of
compatible columns. Let dp[j] be the longest consistent
sequence that ends at column j. Start every column as a
sequence of length 1, then for each later column j try
every earlier column i: if i and j are compatible, extend
the best sequence that ends at i. The answer is the
maximum dp value. Checking only neighboring kept columns
is enough, because the consistency rule never compares
two kept columns that still have another kept column
between them.

UZ:
Ikki ustun, har bir qatorda farq ko'pi bilan limit bo'lsa,
mos hisoblanadi. Saqlangan ketma-ketlik faqat har bir
saqlangan ustun oldingi saqlangan ustun bilan mos bo'lganda
izchil bo'ladi, shuning uchun masala mos ustunlarning eng
uzun o'suvchi zanjiridir. dp[j] j ustunida tugaydigan eng
uzun izchil ketma-ketlik bo'lsin. Har bir ustunni 1
uzunlikdagi ketma-ketlikdan boshlaymiz, so'ng har bir
keyingi j ustun uchun undan oldingi har bir i ustunni
sinab ko'ramiz: agar i va j mos bo'lsa, i da tugaydigan
eng yaxshi ketma-ketlikni uzaytiramiz. Javob eng katta dp
qiymatidir. Faqat qo'shni saqlangan ustunlarni tekshirish
yetarli, chunki izchillik qoidasi orasida yana bir
saqlangan ustun turgan ikki ustunni hech qachon
solishtirmaydi.
"""

from typing import List


class Solution:
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        m, n = len(grid), len(grid[0])

        def compatible(a, b):
            for r in range(m):
                if abs(grid[r][a] - grid[r][b]) > limit:
                    return False
            return True

        dp = [1] * n
        best = 1
        for j in range(n):
            for i in range(j):
                if compatible(i, j) and dp[i] + 1 > dp[j]:
                    dp[j] = dp[i] + 1
            if dp[j] > best:
                best = dp[j]
        return best
