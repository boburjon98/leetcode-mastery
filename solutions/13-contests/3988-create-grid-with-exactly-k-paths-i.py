"""
3988. Create Grid With Exactly K Paths I
https://leetcode.com/problems/create-grid-with-exactly-k-paths-i/

Pattern: Constructive patterns for k ≤ 4
Time: O(m · n)  Space: O(m · n)
m,n ≤ 10; only right/down paths; k ∈ [1,4].

EN:
    Place a small open seed that already has exactly k paths (lookup by k),
    then snake a unique corridor of '.' to grow to m×n (block the rest with
    '#'). Seeds cover 1×1 for k=1, 2×2 for k=2, strips for k=3, and the
    special 3×3 for k=4. If no seed fits (e.g. 1-row grid wanting k>1),
    return [].

UZ:
Avval aniq k ta yo'l beradigan kichik ochiq seed qo'yamiz (k bo'yicha
jadval), keyin m×n gacha yagona '.' koridor bilan o'stiramiz (qolganini
'#'). Seedlar: k=1 uchun 1×1, k=2 uchun 2×2, k=3 uchun strip, k=4 uchun
maxsus 3×3. Seed sig'masa (masalan 1 qator va k>1) — [].
"""

from typing import List

_PATTERNS = [
    [],
    [["."]],
    [["..", ".."]],
    [["..", "..", ".."], ["...", "..."]],
    [
        ["..", "..", "..", ".."],
        ["....", "...."],
        ["..#", "...", "#.."],
    ],
]


class Solution:
    def createGrid(self, m: int, n: int, k: int) -> List[str]:
        for p in _PATTERNS[k]:
            if not (len(p) <= m and len(p[0]) <= n):
                continue
            result = [["#"] * n for _ in range(m)]
            for i in range(len(p)):
                for j in range(len(p[0])):
                    result[i][j] = p[i][j]
            for i in range(len(p), m):
                result[i][len(p[0]) - 1] = "."
            for j in range(len(p[0]), n):
                result[m - 1][j] = "."
            return ["".join(row) for row in result]
        return []
