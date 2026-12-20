"""
3548. Equal Sum Grid Partition II
https://leetcode.com/problems/equal-sum-grid-partition-ii/

Pattern: Horizontal and vertical cuts with one connected discount
Time: O(m * n)  Space: O(m * n)
Split the grid with one straight cut. The two section sums may
differ by at most one cell, and removing that cell must leave its
section connected. m * n ≤ 1e5.

EN:
Try every horizontal cut, then every vertical cut. Equal section
sums already work. Otherwise only the heavier section can drop one
cell, and that cell must equal the sum difference. A section that
is at least 2 by 2 stays connected after any single removal, so a
frequency count is enough. A one-row or one-column section stays
connected only when an endpoint is removed, and a single cell
cannot be removed at all.

UZ:
Har bir gorizontal, so'ng har bir vertikal kesimni sinaymiz. Bo'lim
yig'indilari teng bo'lsa, bu yetarli. Aks holda faqat og'irroq
bo'lim bitta katakni tashlashi mumkin va o'sha katak yig'indilar
farqiga teng bo'lishi kerak. Kamida 2 ga 2 bo'lgan bo'lim bitta
katak olingandan keyin ham bog'langan qoladi, shuning uchun
chastota hisobi yetadi. Bir qatorli yoki bir ustunli bo'lim faqat
chekka katak olinganda bog'langan qoladi, yagona katakni esa olib
bo'lmaydi.
"""

from typing import List


class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        m = len(grid)
        n = len(grid[0])
        total = 0
        freq = {}
        for row in grid:
            for x in row:
                total += x
                freq[x] = freq.get(x, 0) + 1

        def removable_line(cells, need):
            # cells is the ordered line; only endpoints may be removed
            if len(cells) <= 1:
                return False
            return cells[0] == need or cells[-1] == need

        # horizontal cuts
        top_sum = 0
        top_freq = {}
        for r in range(1, m):
            for x in grid[r - 1]:
                top_sum += x
                top_freq[x] = top_freq.get(x, 0) + 1
            bot_sum = total - top_sum
            if top_sum == bot_sum:
                return True
            if top_sum > bot_sum:
                need = top_sum - bot_sum
                h = r
                if h >= 2 and n >= 2:
                    if top_freq.get(need, 0) > 0:
                        return True
                elif n == 1:
                    if r > 1 and (grid[0][0] == need or grid[r - 1][0] == need):
                        return True
                else:
                    if removable_line(grid[0], need):
                        return True
            else:
                need = bot_sum - top_sum
                h = m - r
                if h >= 2 and n >= 2:
                    if freq.get(need, 0) - top_freq.get(need, 0) > 0:
                        return True
                elif n == 1:
                    if h > 1 and (grid[r][0] == need or grid[m - 1][0] == need):
                        return True
                else:
                    if removable_line(grid[m - 1], need):
                        return True

        # vertical cuts
        left_sum = 0
        left_freq = {}
        for c in range(1, n):
            for i in range(m):
                x = grid[i][c - 1]
                left_sum += x
                left_freq[x] = left_freq.get(x, 0) + 1
            right_sum = total - left_sum
            if left_sum == right_sum:
                return True
            if left_sum > right_sum:
                need = left_sum - right_sum
                w = c
                if w >= 2 and m >= 2:
                    if left_freq.get(need, 0) > 0:
                        return True
                elif m == 1:
                    if c > 1 and (grid[0][0] == need or grid[0][c - 1] == need):
                        return True
                else:
                    if removable_line([grid[i][0] for i in range(m)], need):
                        return True
            else:
                need = right_sum - left_sum
                w = n - c
                if w >= 2 and m >= 2:
                    if freq.get(need, 0) - left_freq.get(need, 0) > 0:
                        return True
                elif m == 1:
                    if w > 1 and (grid[0][c] == need or grid[0][n - 1] == need):
                        return True
                else:
                    if removable_line([grid[i][n - 1] for i in range(m)], need):
                        return True
        return False
