"""
3666. Minimum Operations to Equalize Binary String
https://leetcode.com/problems/minimum-operations-to-equalize-binary-string/

Pattern: BFS on zero counts with parity union-find skips
Time: O(n)  Space: O(n)
Each operation flips exactly k characters. The string is all ones
exactly when the zero count is 0. n ≤ 1e5.

EN:
Only the number of zeros matters, not their positions. If the current
count is cur and an operation flips x zeros, the next count is
cur + k - 2x. The feasible x values form an interval, so the reachable
next counts are every second integer between two bounds. Breadth-first
search finds the fewest operations to reach zero zeros. A union-find
array jumps over zero counts that were already visited, so each count
is enqueued once even when many intervals overlap.

UZ:
Faqat nollar soni muhim, ularning o'rni emas. Joriy son cur bo'lsa va
amal x ta nolni aylantirsa, keyingi son cur + k - 2x bo'ladi. Mumkin
bo'lgan x qiymatlari oraliq hosil qiladi, shuning uchun keyingi
yetiladigan sonlar ikki chegara orasidagi har ikkinchi butun sondir.
Kenglik bo'yicha qidiruv nolga nol yetish uchun eng kam amalni topadi.
Union-find massivi allaqachon ko'rilgan nol sonlaridan sakrab o'tadi,
shuning uchun ko'p oraliqlar ustma-ust tushsa ham har son bir marta
navbatga qo'yiladi.
"""


class Solution:
    def minOperations(self, s: str, k: int) -> int:
        from collections import deque

        n = len(s)
        z = s.count("0")
        if z == 0:
            return 0
        # next unvisited zero-count of the same parity
        parent = list(range(n + 3))

        def find(x):
            while x <= n + 2 and parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        dist = [-1] * (n + 1)
        dist[z] = 0
        parent[z] = z + 2
        q = deque([z])
        while q:
            cur = q.popleft()
            lo_x = max(0, k - (n - cur))
            hi_x = min(k, cur)
            if lo_x > hi_x:
                continue
            low = cur + k - 2 * hi_x
            high = cur + k - 2 * lo_x
            y = find(low)
            while y <= high:
                dist[y] = dist[cur] + 1
                if y == 0:
                    return dist[y]
                parent[y] = y + 2
                q.append(y)
                y = find(y + 2)
        return -1
