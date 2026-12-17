"""
4077. Minimize Inversions in a Prefix Tree
https://leetcode.com/problems/minimize-inversions-in-a-prefix-tree/

Pattern: Trie + tree DP (bitmask child order)
Time: O(n · L + n log n)  Space: O(t)  (L≤20, ≤10 children a–j)
Order children to minimize inversions vs target positions.

EN:
    Build a trie; mark word indices at leaves. Bottom-up: for each node,
    collect sorted target-position lists of child subtrees. Pairwise
    cross costs + bitmask DP pick the cheapest child order. If the node
    itself is marked, count inversions against later subtree positions.
    Sum over all nodes.

UZ:
Trie quramiz; barglarda so'z indekslarini belgilaymiz. Past→yuqori: har
tugunda farzand subtree larining target-pozitsiya ro'yxatlari. Juftlik
cross cost + bitmask DP eng arzon tartibni tanlaydi. Tugun o'zi
belgilangan bo'lsa, keyingi subtree lar bilan inversiyalarni qo'shamiz.
"""

from __future__ import annotations

import bisect
import heapq
from typing import Dict, List, Optional


class _Node:
    __slots__ = ("ch", "mark")

    def __init__(self) -> None:
        self.ch: Dict[str, "_Node"] = {}
        self.mark: Optional[int] = None


class Solution:
    def minInversions(self, words: List[str], target: List[int]) -> int:
        n = len(words)
        pos = [0] * n
        for i, x in enumerate(target):
            pos[x] = i

        root = _Node()
        for i, w in enumerate(words):
            cur = root
            for c in w:
                if c not in cur.ch:
                    cur.ch[c] = _Node()
                cur = cur.ch[c]
            cur.mark = i

        def cross_count(A: List[int], B: List[int]) -> int:
            """Pairs (a∈A, b∈B) with b < a — inversions if A before B."""
            j = 0
            cnt = 0
            for a in A:
                while j < len(B) and B[j] < a:
                    j += 1
                cnt += j
            return cnt

        def merge_lists(lists: List[List[int]]) -> List[int]:
            heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
            heapq.heapify(heap)
            out: List[int] = []
            while heap:
                x, i, j = heapq.heappop(heap)
                out.append(x)
                if j + 1 < len(lists[i]):
                    heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
            return out

        ans = 0

        def dfs(node: _Node) -> List[int]:
            nonlocal ans
            child_lists: List[List[int]] = []
            for child in node.ch.values():
                child_lists.append(dfs(child))

            m = len(child_lists)
            if m >= 2:
                cost = [[0] * m for _ in range(m)]
                for a in range(m):
                    for b in range(a + 1, m):
                        c = cross_count(child_lists[a], child_lists[b])
                        cost[a][b] = c
                        cost[b][a] = (
                            len(child_lists[a]) * len(child_lists[b]) - c
                        )
                total = 1 << m
                dp = [0] * total
                cost_total = [[0] * m for _ in range(total)]
                for mask in range(1, total):
                    low = mask & -mask
                    a = low.bit_length() - 1
                    for c in range(m):
                        cost_total[mask][c] = (
                            cost_total[mask ^ low][c] + cost[a][c]
                        )
                    dp[mask] = min(
                        dp[mask ^ (1 << c)] + cost_total[mask ^ (1 << c)][c]
                        for c in range(m)
                        if mask & (1 << c)
                    )
                ans += dp[total - 1]

            lists = list(child_lists)
            if node.mark is not None:
                lists.append([pos[node.mark]])
            merged = merge_lists(lists) if lists else []
            if node.mark is not None:
                ans += bisect.bisect_left(merged, pos[node.mark])
            return merged

        dfs(root)
        return ans
