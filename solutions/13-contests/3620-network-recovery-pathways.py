"""
3620. Network Recovery Pathways
https://leetcode.com/problems/network-recovery-pathways/

Pattern: Binary search the minimum edge, then a DAG shortest path
Time: O((n + m) log C)  Space: O(n + m)
A valid path uses only online intermediate nodes and has total cost
at most k. Its score is the cheapest edge on the path. Return the
maximum score over valid paths, or -1 if none exists.

EN:
The best score is binary-searched. For a candidate score, only edges
at least that expensive may be used. Because the graph is a DAG, one
topological pass finds the cheapest path from node 0 to node n - 1
under that edge filter, skipping offline intermediate nodes. The
candidate works when that path cost is at most k. The search keeps
the largest working score, and it returns -1 when even score 0 has
no valid path.

UZ:
Eng yaxshi ball ikkilik qidiruv bilan topiladi. Nomzod ball uchun
faqat kamida shuncha qimmat qirralardan foydalanish mumkin. Graf
DAG bo'lgani uchun bitta topologik o'tish shu filtr ostida 0 dan
n - 1 gacha eng arzon yo'lni topadi va oflayn oraliq tugunlarni
o'tkazib yuboradi. Nomzod, shu yo'l narxi k dan oshmasa, ishlaydi.
Qidiruv ishlaydigan eng katta ballni saqlaydi va hatto 0 ballda ham
yaroqli yo'l bo'lmasa -1 qaytaradi.
"""


class Solution:
    def findMaxPathScore(
        self, edges: list[list[int]], online: list[bool], k: int
    ) -> int:
        n = len(online)
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        max_cost = 0
        for u, v, c in edges:
            adj[u].append((v, c))
            indeg[v] += 1
            if c > max_cost:
                max_cost = c

        topo = []
        dq = [i for i in range(n) if indeg[i] == 0]
        head = 0
        while head < len(dq):
            u = dq[head]
            head += 1
            topo.append(u)
            for v, _ in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    dq.append(v)

        inf = k + 1

        def feasible(score: int) -> bool:
            dist = [inf] * n
            dist[0] = 0
            for u in topo:
                du = dist[u]
                if du >= inf:
                    continue
                if u != 0 and u != n - 1 and not online[u]:
                    continue
                for v, c in adj[u]:
                    if c < score:
                        continue
                    if v != n - 1 and not online[v]:
                        continue
                    nd = du + c
                    if nd < dist[v]:
                        dist[v] = nd
            return dist[n - 1] <= k

        lo, hi = 0, max_cost
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
