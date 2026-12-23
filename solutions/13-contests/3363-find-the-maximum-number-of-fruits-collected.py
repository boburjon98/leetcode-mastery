"""
3363. Find the Maximum Number of Fruits Collected
https://leetcode.com/problems/find-the-maximum-number-of-fruits-collected/

Pattern: Diagonal collector plus two side DP paths
Time: O(n^2)  Space: O(n^2)
Three children start at (0, 0), (0, n - 1), and (n - 1, 0), each
making exactly n - 1 moves to (n - 1, n - 1). A room is collected
once. Return the maximum fruit total. n ≤ 1000.

EN:
The child from (0, 0) must increase row + column from 0 to
2n - 2 in n - 1 moves. The only way is to take the main diagonal
every time, so those rooms are fixed. The child from (0, n - 1)
moves one row down each time and can stay strictly above the
diagonal until the last room. The child from (n - 1, 0) moves
one column right each time and can stay strictly below the
diagonal until the last room. DP the best fruit sum of each side
path, without counting the shared end room again, and add the
diagonal sum.

UZ:
(0, 0) dan chiqqan bola qator + ustunni n - 1 yurishda 0 dan
2n - 2 gacha oshirishi kerak. Yagona yo'l har safar asosiy
diagonalni olish, shuning uchun bu xonalar belgilangan.
(0, n - 1) dan chiqqan bola har safar bir qator pastga yuradi va
oxirgi xonagacha diagonaldan qat'iy yuqorida qolishi mumkin.
(n - 1, 0) dan chiqqan bola har safar bir ustun o'ngga yuradi va
oxirgi xonagacha diagonaldan qat'iy pastda qolishi mumkin. Har
bir yon yo'lning eng yaxshi meva yig'indisini DP bilan hisoblaymiz,
umumiy oxirgi xonani qayta sanamaymiz va diagonal yig'indisini
qo'shamiz.
"""

from typing import List

class Solution:
    def maxCollectedFruits(self, fruits: List[List[int]]) -> int:
        n = len(fruits)
        diag = sum(fruits[i][i] for i in range(n))
        neg = -10**18
        # child from (0, n-1), stay strictly above diagonal until the end
        top = [[neg] * n for _ in range(n)]
        top[0][n - 1] = fruits[0][n - 1]
        for i in range(n - 1):
            for j in range(n):
                if top[i][j] == neg:
                    continue
                for nj in (j - 1, j, j + 1):
                    if nj < 0 or nj >= n:
                        continue
                    if i + 1 < n - 1 and nj <= i + 1:
                        continue
                    if i + 1 == n - 1 and nj != n - 1:
                        continue
                    add = 0 if i + 1 == n - 1 else fruits[i + 1][nj]
                    top[i + 1][nj] = max(top[i + 1][nj], top[i][j] + add)
        # child from (n-1, 0), stay strictly below diagonal until the end
        bot = [[neg] * n for _ in range(n)]
        bot[n - 1][0] = fruits[n - 1][0]
        for j in range(n - 1):
            for i in range(n):
                if bot[i][j] == neg:
                    continue
                for ni in (i - 1, i, i + 1):
                    if ni < 0 or ni >= n:
                        continue
                    nj = j + 1
                    if nj < n - 1 and ni <= nj:
                        continue
                    if nj == n - 1 and ni != n - 1:
                        continue
                    add = 0 if nj == n - 1 else fruits[ni][nj]
                    bot[ni][nj] = max(bot[ni][nj], bot[i][j] + add)
        return diag + top[n - 1][n - 1] + bot[n - 1][n - 1]
