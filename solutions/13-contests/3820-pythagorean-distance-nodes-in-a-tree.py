"""
3820. Pythagorean Distance Nodes in a Tree
https://leetcode.com/problems/pythagorean-distance-nodes-in-a-tree/

Pattern: Three BFS distances and a Pythagorean check
Time: O(n)  Space: O(n)
A node is special when its distances to x, y, and z form a
Pythagorean triple after sorting. Return how many nodes are special.
n ≤ 1e5.

EN:
Run a breadth-first search from x, from y, and from z to get the
three distances of every node. Sort those distances and test
whether the square of the largest equals the sum of the squares of
the other two. Count the nodes that pass.

UZ:
Har bir tugunning uch masofasini olish uchun x, y va z dan
kenglik bo'yicha qidiruv yuritamiz. Shu masofalarni tartiblaymiz
va eng kattasining kvadrati qolgan ikkisining kvadratlari
yig'indisiga tengligini tekshiramiz. O'tgan tugunlarni sanaymiz.
"""

class Solution:
    def specialNodes(
        self, n: int, edges: list[list[int]], x: int, y: int, z: int
    ) -> int:
        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)

        def dist(src: int) -> list[int]:
            d = [-1] * n
            d[src] = 0
            q = [src]
            for u in q:
                for v in g[u]:
                    if d[v] < 0:
                        d[v] = d[u] + 1
                        q.append(v)
            return d

        dx, dy, dz = dist(x), dist(y), dist(z)
        ans = 0
        for i in range(n):
            a, b, c = sorted((dx[i], dy[i], dz[i]))
            if a * a + b * b == c * c:
                ans += 1
        return ans
