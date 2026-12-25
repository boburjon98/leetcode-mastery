"""
3901. Good Subsequence Queries
https://leetcode.com/problems/good-subsequence-queries/

Pattern: Segment tree (range GCD) + multiplicity count
Time: O((n+q) log n)  Space: O(n)
Only multiples of p can sit in a subsequence with GCD = p.

EN:
    Store x/p when x%p==0 else 0 in a GCD segtree (want global GCD = 1).
    Track how many usable entries. After each update: if GCD≠1 → no; if
    usable < n or n>6 → yes; else try deleting one index and re-query GCD.

UZ:
x%p==0 bo'lsa x/p, aks holda 0 ni GCD segment tree da saqlaymiz (global
GCD=1 kerak). Foydali elementlar sonini kuzatamiz. Har update dan keyin:
GCD≠1 → yo'q; foydali < n yoki n>6 → ha; aks holda bitta indeksni olib
tashlab GCD ni qayta tekshiramiz.
"""

from math import gcd
from typing import List


class Solution:
    def countGoodSubseq(
        self, nums: List[int], p: int, queries: List[List[int]]
    ) -> int:
        n = len(nums)

        def to_b(x: int) -> int:
            return x // p if x % p == 0 else 0

        b = [to_b(x) for x in nums]
        size = 1
        while size < n:
            size <<= 1
        tree = [0] * (2 * size)
        for i, v in enumerate(b):
            tree[size + i] = v
        for i in range(size - 1, 0, -1):
            tree[i] = gcd(tree[i << 1], tree[i << 1 | 1])

        def update(i: int, val: int) -> None:
            node = size + i
            tree[node] = val
            node >>= 1
            while node:
                tree[node] = gcd(tree[node << 1], tree[node << 1 | 1])
                node >>= 1

        def query(l: int, r: int) -> int:
            if l > r:
                return 0
            l += size
            r += size
            res = 0
            while l <= r:
                if l & 1:
                    res = gcd(res, tree[l])
                    l += 1
                if not (r & 1):
                    res = gcd(res, tree[r])
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        cnt = sum(1 for v in b if v)
        ans = 0
        for idx, val in queries:
            if b[idx]:
                cnt -= 1
            nb = to_b(val)
            b[idx] = nb
            update(idx, nb)
            if nb:
                cnt += 1

            if tree[1] != 1:
                continue
            if cnt < n or n > 6:
                ans += 1
                continue
            for i in range(n):
                if gcd(query(0, i - 1), query(i + 1, n - 1)) == 1:
                    ans += 1
                    break
        return ans
