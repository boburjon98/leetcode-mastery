"""
3590. Kth Smallest Path XOR Sum
https://leetcode.com/problems/kth-smallest-path-xor-sum/

Pattern: Small-to-large merge of distinct root-path XOR values
Time: O(n log^2 n + q log n)  Space: O(n)
Each query asks for the k-th smallest distinct path XOR in the
subtree of a node, or -1 if fewer than k distinct values exist.
n, q ≤ 5e4.

EN:
The path XOR of every node is the XOR of vals from the root down to
that node. A postorder pass builds, for each subtree, a sorted list
of the distinct path XORs. The largest child list is reused, and
every smaller child list is merged into it, skipping values already
present. The node's own path XOR is then inserted. A query reads the
k-th value from that sorted list, or returns -1 when k is larger
than the number of distinct values.

UZ:
Har bir tugunning yo'l XOR qiymati ildizdan shu tugungacha vals
qiymatlarining XOR idir. Postorder yurish har bir qism daraxt uchun
takrorlanmagan yo'l XOR qiymatlarining tartiblangan ro'yxatini
quradi. Eng katta bola ro'yxati qayta ishlatiladi va har bir
kichikroq bola ro'yxati unga qo'shiladi, allaqachon bor qiymatlar
o'tkazib yuboriladi. Keyin tugunning o'z yo'l XOR qiymati kiritiladi.
So'rov shu tartiblangan ro'yxatdan k-chi qiymatni o'qiydi, yoki k
takrorlanmagan qiymatlar sonidan katta bo'lsa -1 qaytaradi.
"""

from typing import List


class Solution:
    def kthSmallest(
        self, par: List[int], vals: List[int], queries: List[List[int]]
    ) -> List[int]:
        narvetholi = (par, vals, queries)
        par, vals, queries = narvetholi
        from sortedcontainers import SortedList

        n = len(vals)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[par[i]].append(i)

        pxor = [0] * n
        order = []
        stack = [0]
        pxor[0] = vals[0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in children[u]:
                pxor[v] = pxor[u] ^ vals[v]
                stack.append(v)

        q_at = [[] for _ in range(n)]
        for idx, (u, k) in enumerate(queries):
            q_at[u].append((idx, k))
        ans = [-1] * len(queries)

        bags = [None] * n
        sets = [None] * n
        for u in reversed(order):
            big = None
            big_set = None
            for v in children[u]:
                if big is None or len(bags[v]) > len(big):
                    big = bags[v]
                    big_set = sets[v]
            if big is None:
                big = SortedList()
                big_set = set()
            else:
                for v in children[u]:
                    if bags[v] is big:
                        continue
                    for x in bags[v]:
                        if x not in big_set:
                            big_set.add(x)
                            big.add(x)
            if pxor[u] not in big_set:
                big_set.add(pxor[u])
                big.add(pxor[u])
            bags[u] = big
            sets[u] = big_set
            for idx, k in q_at[u]:
                if k <= len(big):
                    ans[idx] = big[k - 1]
        return ans
