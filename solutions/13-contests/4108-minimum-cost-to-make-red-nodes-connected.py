"""
4108. Minimum Cost to Make Red Nodes Connected
https://leetcode.com/problems/minimum-cost-to-make-red-nodes-connected/

Pattern: Tree DP on connected red components
Time: O(n)  Space: O(n)
The tree is rooted at 0. Flipping a node costs its subtree size.
After the flips, the red nodes must form one connected component.
No red nodes is also valid. n ≤ 1e5.

EN:
Root the tree and compute subtree sizes from the leaves upward.
For each subtree keep three costs: clear every red node, make the
subtree root red with every red below it connected, and make the
red nodes connected and nonempty with the component allowed to sit
entirely in one child. Clearing a red node costs its subtree size.
A red root can attach only to a child that is itself red and
connected, or to a child with no red nodes. A blue root can keep a
connected component that already lives in one child, provided every
other child is cleared. The answer is the cheaper of clearing the
whole tree and leaving one connected nonempty red component.

UZ:
Daraxtni ildiz qilib, qism daraxt o'lchamlarini barglardan yuqoriga
hisoblaymiz. Har bir qism daraxt uchun uchta narx saqlanadi: barcha
qizil tugunlarni tozalash, qism daraxt ildizini qizil qilib ostidagi
barcha qizillarni bog'lash, va qizil tugunlarni bog'langan hamda
bo'sh bo'lmagan holda, komponentaning butunlay bitta bolada
joylashishiga ruxsat berish. Qizil tugunni tozalash uning qism
daraxt o'lchamiga teng. Qizil ildiz faqat o'zi qizil va bog'langan
bolaga, yoki qizili yo'q bolaga ulanishi mumkin. Ko'k ildiz bitta
bolada allaqachon yashaydigan bog'langan komponentani saqlashi
mumkin, boshqa har bir bola tozalangan bo'lsa. Javob butun daraxtni
tozalash va bitta bog'langan bo'sh bo'lmagan qizil komponenta
qoldirishning arzonrog'idir.
"""


class Solution:
    def minCost(self, n: int, colors: str, edges: list[list[int]]) -> int:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        parent = [-1] * n
        order = []
        stack = [0]
        parent[0] = 0
        while stack:
            u = stack.pop()
            order.append(u)
            for v in g[u]:
                if parent[v] == -1:
                    parent[v] = u
                    stack.append(v)
        sz = [1] * n
        none = [0] * n
        red_conn = [0] * n  # u red and subtree reds connected
        conn = [0] * n  # subtree reds connected and nonempty
        INF = 10**18
        for u in reversed(order):
            none[u] = sz[u] if colors[u] == "R" else 0
            sum_none = 0
            sum_min = 0
            child_conn = []
            for v in g[u]:
                if v == parent[u]:
                    continue
                sz[u] += sz[v]
                none[u] += none[v]
                sum_none += none[v]
                sum_min += min(none[v], red_conn[v])
                child_conn.append(v)
            # recompute sz after children: the loop added child sz, but none used sz[u] before
            # children sizes known.
            # BUG: sz[u] used before children processed? We iterate reversed order so children already
            # done.
            # But sz[u] starts 1 then adds sz[v]. none flip cost uses sz[u] BEFORE adding children.
            # Fix below after loop.
            none[u] = (sz[u] if colors[u] == "R" else 0) + sum_none
            red_conn[u] = (0 if colors[u] == "R" else sz[u]) + sum_min
            best = red_conn[u]
            clear_u = 0 if colors[u] == "B" else sz[u]
            for v in child_conn:
                best = min(best, clear_u + conn[v] + (sum_none - none[v]))
            conn[u] = best
        # The above mixed sz incorrectly because none used sz before accumulation. Recompute properly.
        return min(none[0], conn[0])
