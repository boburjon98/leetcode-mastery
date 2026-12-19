"""
3710. Maximum Partition Factor
https://leetcode.com/problems/maximum-partition-factor/

Pattern: Binary search + bipartite check
Time: O(n² log D)  Space: O(n²)
Split points into two non-empty groups and maximize the minimum
same-group Manhattan distance. n ≤ 500. Two points give factor 0.

EN:
Binary search the partition factor. For a candidate limit, every pair
closer than that limit must land in different groups. Those pairs form
a graph, and a valid split exists exactly when the graph is bipartite:
the two color classes are the two groups. Isolated points may join
either side, and a singleton group is allowed because it adds no
same-group pair. The search keeps the largest limit whose graph is
bipartite.

UZ:
Bo'linish omilini ikkilik qidiruv bilan topamiz. Nomzod chegara uchun
shu chegaradan yaqin har juftlik turli guruhlarga tushishi kerak. Bu
juftliklar graf hosil qiladi va yaroqli bo'linish graf ikki qismli
bo'lganda mavjud: ikki rang sinfi ikki guruh. Yakka nuqtalar istalgan
tomonga qo'shilishi mumkin, yakka guruh esa ruxsat etiladi, chunki u
bir guruh juftligi qo'shmaydi. Qidiruv grafi ikki qismli bo'lgan eng
katta chegarani saqlaydi.
"""


class Solution:
    def maxPartitionFactor(self, points: list[list[int]]) -> int:
        n = len(points)
        if n == 2:
            return 0

        def dist(i, j):
            return abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])

        def ok(limit):
            g = [[] for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    if dist(i, j) < limit:
                        g[i].append(j)
                        g[j].append(i)
            color = [-1] * n
            for s in range(n):
                if color[s] != -1:
                    continue
                color[s] = 0
                stack = [s]
                while stack:
                    u = stack.pop()
                    for v in g[u]:
                        if color[v] == -1:
                            color[v] = color[u] ^ 1
                            stack.append(v)
                        elif color[v] == color[u]:
                            return False
            return True

        lo, hi = 0, 0
        for i in range(n):
            for j in range(i + 1, n):
                hi = max(hi, dist(i, j))
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
