"""
4135. Minimum Steps to Target Cell
https://leetcode.com/problems/minimum-steps-to-target-cell/

Pattern: Grid BFS from outward-open boundary cells
Time: O(mn)  Space: O(mn)

EN:
Each cell mask opens Up/Right/Down/Left (bits 0..3). Enter only through a
boundary side that faces outside; that entry costs 1, then each hop costs 1.
Seed BFS with every boundary cell that has an outward open bit, then expand
through open directions. First time we hit target is the min steps; else -1.

UZ:
Har katak maskasi Yuqori/O'ng/Past/Chap (0..3 bit) ni ochadi. Faqat tashqariga
qarab ochiq chegara tomondan kirish mumkin; kirish 1 qadam, keyin har o'tish 1.
BFS ni tashqi ochiq biti bor barcha chegara kataklaridan boshlaymiz, ochiq
yo'nalishlar bo'ylab yoyamiz. Target ga birinchi yetish — min qadam; bo'lmasa -1.
"""

from typing import List


class Solution:
    def minStepsToTarget(self, grid: List[List[int]], target: List[int]) -> int:
        dirs = (-1, 0, 1, 0, -1)
        m, n = len(grid), len(grid[0])
        q: list[tuple[int, int]] = []
        vis = [[False] * n for _ in range(m)]
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                a = i == 0 and (x >> 0 & 1) == 1
                b = i == m - 1 and (x >> 2 & 1) == 1
                c = j == 0 and (x >> 3 & 1) == 1
                d = j == n - 1 and (x >> 1 & 1) == 1
                if a or b or c or d:
                    vis[i][j] = True
                    q.append((i, j))

        ans = 1
        while q:
            nq: list[tuple[int, int]] = []
            for i, j in q:
                if i == target[0] and j == target[1]:
                    return ans
                for k in range(4):
                    if grid[i][j] >> k & 1:
                        x, y = i + dirs[k], j + dirs[k + 1]
                        if 0 <= x < m and 0 <= y < n and not vis[x][y]:
                            vis[x][y] = True
                            nq.append((x, y))
            q = nq
            ans += 1
        return -1
