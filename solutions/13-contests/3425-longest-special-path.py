"""
3425. Longest Special Path
https://leetcode.com/problems/longest-special-path/

Pattern: Root-to-node DFS with a unique-value window
Time: O(n)  Space: O(n)
On a rooted tree, a special path goes downward and uses
each node value at most once. Return the longest such path
length and, among those longest paths, the fewest nodes.
n ≤ 5e4.

EN:
Walk the tree from the root while remembering the depth of
the latest occurrence of each value on the current root
path. If that value already appears inside the current
unique window, move the window start to just after the
earlier occurrence. The path from the window start to the
current node is special; compare its length, and on a tie
keep the path with fewer nodes. After visiting a node,
restore the previous occurrence of its value so sibling
branches see the correct history.

UZ:
Daraxtni ildizdan aylanib, joriy ildiz yo'lida har bir
qiymatning oxirgi uchrash chuqurligini eslab qolamiz. Agar
shu qiymat joriy noyob oynada allaqachon bo'lsa, oyna
boshlanishini oldingi uchrashdan keyinga suramiz. Oyna
boshidan joriy tugungacha bo'lgan yo'l maxsus; uning
uzunligini solishtiramiz va teng bo'lsa kamroq tugunli
yo'lni saqlaymiz. Tugunni ko'rib chiqqach, uning qiymatining
oldingi uchrashini tiklaymiz, shunda qo'shni shoxlar to'g'ri
tarixni ko'radi.
"""

from typing import List


class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        n = len(nums)
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        best_len = 0
        best_nodes = 1
        last = {}
        # iterative DFS: (node, parent, dist, depth, window start depth, stage)
        # stage 0 enter, 1 exit
        dist = [0] * n
        depth = [0] * n
        import sys
        sys.setrecursionlimit(100000)
        dist_at_depth = {}

        def dfs(u, p, window):
            nonlocal best_len, best_nodes
            val = nums[u]
            prev = last.get(val, -1)
            if prev >= window:
                window = prev + 1
            last[val] = depth[u]
            length = dist[u] - dist_at_depth[window]
            nodes = depth[u] - window + 1
            if length > best_len or (length == best_len and nodes < best_nodes):
                best_len = length
                best_nodes = nodes
            for v, w in graph[u]:
                if v == p:
                    continue
                depth[v] = depth[u] + 1
                dist[v] = dist[u] + w
                dist_at_depth[depth[v]] = dist[v]
                dfs(v, u, window)
            if prev == -1:
                last.pop(val, None)
            else:
                last[val] = prev

        dist_at_depth[0] = 0
        dfs(0, -1, 0)
        return [best_len, best_nodes]
