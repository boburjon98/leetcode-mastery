"""
3283. Maximum Number of Moves to Kill All Pawns
https://leetcode.com/problems/maximum-number-of-moves-to-kill-all-pawns/

Pattern: Knight BFS distances plus a minimax bitmask game
Time: O(n * 50^2 + n^2 * 2^n)  Space: O(n * 50^2 + n * 2^n)
A knight and at most 15 pawns sit on a 50 by 50 board.
Alice and Bob take turns capturing one chosen pawn in the
fewest knight moves. Alice maximizes the total moves and
Bob minimizes them. Return that total.

EN:
The cost of a capture depends only on the knight's current
square and the chosen pawn, so a BFS from every relevant
square gives those distances. After that the board no longer
matters. Each game state is the pawn the knight stands on
and the set of pawns still left. Alice chooses the capture
that leaves the largest remaining total, and Bob chooses the
one that leaves the smallest. Memoizing those states covers
every optimal line of play.

UZ:
Bitta olish narxi faqat ritsarning joriy katagiga va tanlangan
piyodaga bog'liq, shuning uchun har bir kerakli katakdan BFS
shu masofalarni beradi. Shundan keyin taxta endi ahamiyatsiz.
Har bir o'yin holati ritsar turgan piyoda va hali qolgan
piyodalar to'plamidir. Alice qolgan jami yurishni eng katta
qoldiradigan olishni tanlaydi, Bob esa eng kichik qoldiradiganini.
Shu holatlarni eslab qolish har bir optimal o'yin yo'lini qamrab oladi.
"""


from typing import List
from collections import deque


class Solution:
    def maxMoves(self, kx: int, ky: int, positions: List[List[int]]) -> int:
        pts = [[kx, ky]] + positions
        n = len(positions)
        dirs = [(1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1)]
        dirs.append((-2, -1))

        def knight_dist(sx, sy):
            dist = [[-1] * 50 for _ in range(50)]
            dist[sx][sy] = 0
            q = deque([(sx, sy)])
            while q:
                x, y = q.popleft()
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 50 and 0 <= ny < 50 and dist[nx][ny] == -1:
                        dist[nx][ny] = dist[x][y] + 1
                        q.append((nx, ny))
            return dist

        grids = [knight_dist(x, y) for x, y in pts]
        dist = [
            [grids[i][pts[j][0]][pts[j][1]] for j in range(n + 1)]
            for i in range(n + 1)
        ]
        memo = {}

        def dfs(cur, mask):
            if mask == 0:
                return 0
            key = (cur, mask)
            if key in memo:
                return memo[key]
            alice = (n - mask.bit_count()) % 2 == 0
            best = 0 if alice else 10**9
            for i in range(n):
                if mask >> i & 1:
                    step = dist[cur][i + 1] + dfs(i + 1, mask ^ (1 << i))
                    best = max(best, step) if alice else min(best, step)
            memo[key] = best
            return best

        return dfs(0, (1 << n) - 1)
