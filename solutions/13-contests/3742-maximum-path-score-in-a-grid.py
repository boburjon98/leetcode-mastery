"""
3742. Maximum Path Score in a Grid
https://leetcode.com/problems/maximum-path-score-in-a-grid/

Pattern: Grid DP over remaining path cost
Time: O(m n k)  Space: O(n k)
Move only right or down from the top-left cell to the
bottom-right cell. A cell with value 0 adds score 0 and
cost 0; a cell with value 1 or 2 adds that score and cost 1.
Return the maximum score with total cost at most k, or -1.
m, n ≤ 200, k ≤ 1e3.

EN:
Keep, for each cell and each spent cost, the best score of a
path that reaches that cell with that cost. The start cell
is fixed at cost 0 and score 0. Every other cell takes the
better score arriving from above or from the left, then adds
its own score and cost if the new cost stays within k.
The answer is the best score among costs at most k at the
destination, or -1 if no such path exists.

UZ:
Har bir katak va sarflangan har bir narx uchun shu katakka
shu narx bilan yetib kelgan yo'lning eng yaxshi ballini
saqlaymiz. Boshlang'ich katak narxi 0 va balli 0. Boshqa
har bir katak yuqoridan yoki chapdan kelgan yaxshiroq ballni
oladi, so'ng yangi narx k dan oshmasa o'z balli va narxini
qo'shadi. Javob manzilda k dan oshmaydigan narxlar orasidagi
eng yaxshi ball, yoki bunday yo'l bo'lmasa -1.
"""

from typing import List


class Solution:
    def maxPathScore(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        NEG = -10**9
        # dp[j][c] = max score at current row, column j, cost c
        prev = [[NEG] * (k + 1) for _ in range(n)]
        # start cell is 0, cost 0, score 0
        cur_cost_cap = k
        for i in range(m):
            cur = [[NEG] * (k + 1) for _ in range(n)]
            for j in range(n):
                val = grid[i][j]
                add = val
                cost = 0 if val == 0 else 1
                if i == 0 and j == 0:
                    if cost <= k:
                        cur[j][cost] = add
                    continue
                best_in = [NEG] * (k + 1)
                if i > 0:
                    for c in range(k + 1):
                        if prev[j][c] > best_in[c]:
                            best_in[c] = prev[j][c]
                if j > 0:
                    for c in range(k + 1):
                        if cur[j - 1][c] > best_in[c]:
                            best_in[c] = cur[j - 1][c]
                for c in range(cost, k + 1):
                    if best_in[c - cost] > NEG // 2:
                        cur[j][c] = best_in[c - cost] + add
            prev = cur
        ans = max(prev[n - 1])
        return ans if ans > NEG // 2 else -1
