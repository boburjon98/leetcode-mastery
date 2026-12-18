"""
3873. Maximum Points Activated with One Addition
https://leetcode.com/problems/maximum-points-activated-with-one-addition/

Pattern: Union-find on x/y coordinates
Time: O(n α(n) + n log n)  Space: O(n)
Add one unused point; activation spreads on shared x or y. n ≤ 1e5.

EN:
Compress x and y values to ranks and treat each distinct x as a node
0..nx-1 and each distinct y as nx+ys[y]. Every point unions its x-node
with its y-node, so points that share a row or column fall in one
component. Size[root] counts points, not coordinate nodes. A new point
can touch at most two components: pick an existing x from one and an
existing y from the other. That cell is empty, otherwise the components
would already be joined. The best score is therefore the largest
component plus 1, or the two largest plus 1 when a second component
exists.

UZ:
x va y qiymatlarni ranklarga siqib, har bir x ni 0..nx-1 tugun, har bir
y ni nx+ys[y] tugun qilamiz. Har bir nuqta o'z x va y tugunini
birlashtiradi — bir qator yoki ustundagi nuqtalar bitta komponentada.
size[root] nuqtalar sonini sanaydi. Yangi nuqta ko'pi bilan ikki
komponentaga tegadi: biridan mavjud x, ikkinchisidan mavjud y. Bu katak
bo'sh, aks holda komponentalar allaqachon birlashgan bo'lardi. Eng yaxshi
javob eng katta komponenta + 1, ikkinchi komponenta bo'lsa ikkalasi + 1.
"""

from typing import List


class Solution:
    def maxActivated(self, points: List[List[int]]) -> int:
        xs = {}
        ys = {}
        for x, y in points:
            if x not in xs:
                xs[x] = len(xs)
            if y not in ys:
                ys[y] = len(ys)
        nx, ny = len(xs), len(ys)
        parent = list(range(nx + ny))
        rank = [0] * (nx + ny)

        def find(a: int) -> int:
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        for x, y in points:
            union(xs[x], nx + ys[y])

        size: dict[int, int] = {}
        for x, y in points:
            r = find(xs[x])
            size[r] = size.get(r, 0) + 1
        comps = sorted(size.values(), reverse=True)
        best = comps[0] + 1
        if len(comps) >= 2:
            best = max(best, comps[0] + comps[1] + 1)
        return best
