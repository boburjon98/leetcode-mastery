"""
4015. Weighted Sum of a Tree
https://leetcode.com/problems/weighted-sum-of-a-tree/

Pattern: Tree DFS / BFS depths
Time: O(n)  Space: O(n)
Weight(i) = nums[i] * (h − depth[i] + 1); root depth = 1.

EN:
    Build children from parent[]. Iterative DFS: depth[0]=1, propagate
    depth[v]=depth[u]+1, track height h = max depth. Answer is
    sum nums[i] * (h − depth[i] + 1).

UZ:
parent[] dan children quramiz. Iterativ DFS: depth[0]=1, depth[v]=
depth[u]+1, balandlik h = max depth. Javob: sum nums[i]*(h−depth[i]+1).
"""

from typing import List


class Solution:
    def weightedSum(self, parent: List[int], nums: List[int]) -> int:
        n = len(parent)
        children: List[List[int]] = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        depth = [0] * n
        depth[0] = 1
        stack = [0]
        h = 1

        while stack:
            u = stack.pop()
            for v in children[u]:
                depth[v] = depth[u] + 1
                if depth[v] > h:
                    h = depth[v]
                stack.append(v)

        return sum(nums[i] * (h - depth[i] + 1) for i in range(n))
