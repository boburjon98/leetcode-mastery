"""
3534. Path Existence Queries in a Graph II
https://leetcode.com/problems/path-existence-queries-in-a-graph-ii/

Pattern: Sort by value, jump to the farthest reachable node, then lift
Time: O((n + q) log n)  Space: O(n log n)
Nodes i and j share an edge when |nums[i] - nums[j]| ≤ maxDiff.
Answer each query with the shortest path length, or -1.
n ≤ 1e5, queries ≤ 1e5.

EN:
Sort the nodes by value. From a sorted position, one edge can
reach every later node whose value is within maxDiff, and the
farthest such node is enough because a shorter hop cannot open
nodes that the farthest hop misses. A gap larger than maxDiff
splits the sorted order into separate components. For a query,
map both nodes into that order. If they lie in different
components, the answer is -1. Otherwise binary lifting finds
the fewest farthest-jumps needed to reach the right-hand node.

UZ:
Tugunlarni qiymat bo'yicha saralaymiz. Saralangan pozitsiyadan
bitta qirra qiymati maxDiff ichida bo'lgan keyingi barcha
tugunlarga yetadi va eng uzoq shunday tugun yetarli, chunki
qisqaroq sakrash eng uzoq sakrash ochmagan tugunlarni ochmaydi.
maxDiff dan katta uzilish saralangan tartibni alohida
komponentlarga bo'ladi. So'rov uchun ikkala tugunni shu tartibga
o'tkazamiz. Ular turli komponentda bo'lsa, javob -1. Aks holda
ikkilik ko'tarish o'ngdagi tugunga yetish uchun eng kam uzoq
sakrashlar sonini topadi.
"""

from typing import List


class Solution:
    def pathExistenceQueries(
        self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]
    ) -> List[int]:
        order = sorted(range(n), key=lambda i: nums[i])
        pos = [0] * n
        vals = [0] * n
        for i, idx in enumerate(order):
            pos[idx] = i
            vals[i] = nums[idx]

        # farthest right index reachable in one step from each sorted position
        right = [0] * n
        r = 0
        for i in range(n):
            if r < i:
                r = i
            while r + 1 < n and vals[r + 1] - vals[i] <= maxDiff:
                r += 1
            right[i] = r

        LOG = 17
        up = [right]
        for _ in range(1, LOG):
            prev = up[-1]
            up.append([prev[prev[i]] for i in range(n)])

        comp = [0] * n
        cid = 0
        for i in range(1, n):
            if vals[i] - vals[i - 1] > maxDiff:
                cid += 1
            comp[i] = cid

        def jumps(a: int, b: int) -> int:
            if a == b:
                return 0
            if a > b:
                a, b = b, a
            if comp[a] != comp[b]:
                return -1
            steps = 0
            for k in range(LOG - 1, -1, -1):
                if up[k][a] < b:
                    a = up[k][a]
                    steps += 1 << k
            return steps + 1

        return [jumps(pos[u], pos[v]) for u, v in queries]
