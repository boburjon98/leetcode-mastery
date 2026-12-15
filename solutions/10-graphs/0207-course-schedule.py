"""
207. Course Schedule
https://leetcode.com/problems/course-schedule/

Pattern: Graphs — cycle detection via Kahn topological sort.
Time: O(V + E)  Space: O(V + E)
"""

from collections import deque
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        indeg = [0] * numCourses
        for a, b in prerequisites:
            graph[b].append(a)
            indeg[a] += 1

        q = deque([i for i, d in enumerate(indeg) if d == 0])
        taken = 0
        while q:
            node = q.popleft()
            taken += 1
            for nxt in graph[node]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    q.append(nxt)
        return taken == numCourses
