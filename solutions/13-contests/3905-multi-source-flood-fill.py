"""
3905. Multi Source Flood Fill
https://leetcode.com/problems/multi-source-flood-fill/

Pattern: Multi-source BFS with same-time maximum color
Time: O(n m)  Space: O(n m)
Every colored cell spreads to four neighbors at once. When several
colors arrive together, the cell keeps the largest color.
n * m ≤ 1e5.

EN:
Flatten the grid and start a breadth-first search from every source
at distance 0. The first time a cell is reached, record that distance
and color, then enqueue it. A later arrival at the same distance does
not enqueue the cell again, but it replaces the color when the newly
arrived color is larger. Because breadth-first order finishes every
cell of the previous distance before spreading the current distance,
each cell is finalized before it paints its neighbors. The filled
colors are then reshaped into the n by m grid.

UZ:
To'rni tekislaymiz va har manbadan 0 masofada kenglik bo'yicha
qidiruvni boshlaymiz. Katak birinchi marta yetilganda masofa va rang
yoziladi, keyin navbatga qo'yiladi. Xuddi shu masofadagi keyingi
kelish katakni qayta navbatga qo'ymaydi, lekin yangi rang kattaroq
bo'lsa rangni almashtiradi. Kenglik tartibi oldingi masofadagi barcha
kataklarni joriy masofani yoyishdan oldin tugatgani uchun har katak
qo'shnilarini bo'yashdan oldin yakunlanadi. To'ldirilgan ranglar
keyin n ga m to'rga qayta joylanadi.
"""


class Solution:
    def colorGrid(self, n: int, m: int, sources: list[list[int]]) -> list[list[int]]:
        from collections import deque

        size = n * m
        dist = [-1] * size
        col = [0] * size
        q = deque()
        for r, c, color in sources:
            idx = r * m + c
            dist[idx] = 0
            col[idx] = color
            q.append(idx)
        dirs = (1, -1, m, -m)
        while q:
            u = q.popleft()
            r, c = divmod(u, m)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= n or nc < 0 or nc >= m:
                    continue
                v = nr * m + nc
                nd = dist[u] + 1
                if dist[v] == -1:
                    dist[v] = nd
                    col[v] = col[u]
                    q.append(v)
                elif dist[v] == nd and col[u] > col[v]:
                    col[v] = col[u]
        grid = []
        for r in range(n):
            grid.append(col[r * m:(r + 1) * m])
        return grid
