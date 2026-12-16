"""
4122. Earliest Signal Activation Times
https://leetcode.com/problems/earliest-signal-activation-times/

Pattern: Event simulation / Dijkstra-style min-heap
Time: O((n + m) log m)  Space: O(n + m)

EN:
Node 0 starts at time 0 and fires once along every out-edge. Other nodes
activate on the earliest time they have collected requiredSignals[i] arrivals
from distinct in-neighbors (no parallel edges, so each arrival is unique).
Process arrival events in a min-heap by time; the moment the count hits the
threshold, record ans[v] and enqueue that node's outgoing signals. Already
active nodes ignore later arrivals.

UZ:
0-tugun 0 da yonadi va har chiqish qirrasi bo'ylab bir marta signal yuboradi.
Boshqa tugun requiredSignals[i] ta turli kirish qo'shnidan signal to'plagan
eng erta vaqtda yonadi (parallel qirra yo'q — har kelish noyob). Kelish
voqealarini min-heap da vaqt bo'yicha qayta ishlaymiz; hisob chegaraga yetganda
ans[v] ni yozib, chiqish signallarini navbatga qo'yamiz. Allaqachon yonib
turgan tugun keyingi signallarni e'tiborsiz qoldiradi.
"""

import heapq
from typing import List


class Solution:
    def earliestActivationTimes(
        self, n: int, edges: List[List[int]], requiredSignals: List[int]
    ) -> List[int]:
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, d in edges:
            adj[u].append((v, d))

        ans = [-1] * n
        cnt = [0] * n
        heap: list[tuple[int, int]] = []
        ans[0] = 0
        for v, d in adj[0]:
            heapq.heappush(heap, (d, v))

        while heap:
            t, v = heapq.heappop(heap)
            if ans[v] != -1:
                continue
            cnt[v] += 1
            if cnt[v] >= requiredSignals[v]:
                ans[v] = t
                for w, d in adj[v]:
                    if ans[w] == -1:
                        heapq.heappush(heap, (t + d, w))
        return ans
