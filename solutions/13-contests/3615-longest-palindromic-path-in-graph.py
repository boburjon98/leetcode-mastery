"""
3615. Longest Palindromic Path in Graph
https://leetcode.com/problems/longest-palindromic-path-in-graph/

Pattern: Bitmask search that grows a palindrome from both ends
Time: O(2^n * n^2)  Space: O(2^n * n^2)
A path may visit each node at most once. Its labels must form a
palindrome. n ≤ 14, so the used-node set fits in a bitmask.

EN:
A palindrome can be grown from the center outward. Start from every
single node, and from every edge whose two labels are equal. A state
stores the used nodes and the two current ends. From a state, extend
both ends to unused neighbors whose labels match, then store the new
state by path length. Each pair of ends is recorded once per used
set. The answer is the longest stored path, and a single node always
gives length 1.

UZ:
Palindromni markazdan tashqariga o'stirish mumkin. Har bir yolg'iz
tugundan va ikkala yorlig'i teng bo'lgan har bir qirradan
boshlaymiz. Holat ishlatilgan tugunlarni va joriy ikki uchni
saqlaydi. Holatdan ikkala uchni yorliqlari mos keladigan
ishlatilmagan qo'shnilarga kengaytiramiz, keyin yangi holatni yo'l
uzunligi bo'yicha saqlaymiz. Har bir uch juftligi har bir
ishlatilgan to'plam uchun bir marta yoziladi. Javob eng uzun
saqlangan yo'l, yolg'iz tugun esa doim 1 uzunlik beradi.
"""


class Solution:
    def maxLen(self, n: int, edges: list[list[int]], label: str) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        # visited[mask] is a bitset over u*n+v, stored as int
        visited = [0] * (1 << n)
        best = 1
        stack_masks = []
        # buckets by size
        buckets = [[] for _ in range(n + 1)]

        def add(mask, u, v, size):
            bit = 1 << (u * n + v)
            if visited[mask] & bit:
                return
            visited[mask] |= bit
            buckets[size].append((mask, u, v))

        for u in range(n):
            add(1 << u, u, u, 1)
        for u, v in edges:
            if label[u] == label[v]:
                mask = (1 << u) | (1 << v)
                add(mask, u, v, 2)
                add(mask, v, u, 2)
                best = 2
        lab = label
        for size in range(1, n - 1):
            for mask, u, v in buckets[size]:
                for a in adj[u]:
                    ba = 1 << a
                    if mask & ba:
                        continue
                    la = lab[a]
                    for b in adj[v]:
                        if a == b or (mask & (1 << b)) or lab[b] != la:
                            continue
                        nmask = mask | ba | (1 << b)
                        add(nmask, a, b, size + 2)
                        if size + 2 > best:
                            best = size + 2
        return best
