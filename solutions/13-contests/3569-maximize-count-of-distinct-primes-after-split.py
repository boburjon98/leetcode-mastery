"""
3569. Maximize Count of Distinct Primes After Split
https://leetcode.com/problems/maximize-count-of-distinct-primes-after-split/

Pattern: Split coverage of each prime on a lazy segment tree
Time: O(MAXV + (n + q) log n)  Space: O(MAXV + n)
After each persistent update, split the array into a non-empty
prefix and suffix and maximize the sum of distinct prime counts
in the two parts. n, q ≤ 5e4, values ≤ 1e5.

EN:
A prime contributes 1 to every split, and one extra point on the
splits that place its first and last occurrences on opposite sides.
Keep the occurrence indices of each prime in a SortedList. A lazy
segment tree stores, for every split, the current sum of those
contributions. An update removes the old prime's coverage, moves
the index, and adds the new coverage. The tree maximum is the
answer for that query.

UZ:
Har bir tub son har bir bo'linishga 1 qo'shadi va birinchi hamda
oxirgi uchrashlari qarama-qarshi tomonda qoladigan bo'linishlarga
yana 1 qo'shadi. Har bir tub sonning indekslarini SortedList da
saqlaymiz. Lazy segment tree har bir bo'linish uchun shu hissalar
yig'indisini saqlaydi. Yangilanish eski tub sonning qamrovini
olib tashlaydi, indeksni ko'chiradi va yangi qamrovni qo'shadi.
Daraxt maksimumi shu so'rov javobidir.
"""

from typing import List


class Solution:
    def maximumCount(
        self, nums: List[int], queries: List[List[int]]
    ) -> List[int]:
        from sortedcontainers import SortedList

        MAXV = 100000
        is_prime = [False] * (MAXV + 1)
        sieve = [True] * (MAXV + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(MAXV ** 0.5) + 1):
            if sieve[i]:
                step = i
                start = i * i
                sieve[start:MAXV + 1:step] = [False] * (((MAXV - start) // step) + 1)
        is_prime = sieve

        n = len(nums)
        # coverage over split positions k = 1..n-1, stored at index k-1
        size = n - 1
        tree_max = [0] * (4 * size)
        tree_lazy = [0] * (4 * size)

        def push(node):
            if tree_lazy[node]:
                v = tree_lazy[node]
                for ch in (node * 2, node * 2 + 1):
                    tree_max[ch] += v
                    tree_lazy[ch] += v
                tree_lazy[node] = 0

        def range_add(node, l, r, ql, qr, val):
            if ql > r or qr < l:
                return
            if ql <= l and r <= qr:
                tree_max[node] += val
                tree_lazy[node] += val
                return
            push(node)
            mid = (l + r) // 2
            range_add(node * 2, l, mid, ql, qr, val)
            range_add(node * 2 + 1, mid + 1, r, ql, qr, val)
            tree_max[node] = max(tree_max[node * 2], tree_max[node * 2 + 1])

        pos = {}
        nums = list(nums)

        def cover(p, delta):
            sl = pos.get(p)
            if not sl:
                return
            first, last = sl[0], sl[-1]
            range_add(1, 0, size - 1, 0, size - 1, delta)
            if first < last:
                range_add(1, 0, size - 1, first, last - 1, delta)

        for i, x in enumerate(nums):
            if is_prime[x]:
                pos.setdefault(x, SortedList()).add(i)
        for p in pos:
            cover(p, 1)

        ans = []
        for idx, val in queries:
            old = nums[idx]
            if old != val:
                if is_prime[old]:
                    cover(old, -1)
                    pos[old].remove(idx)
                    if not pos[old]:
                        del pos[old]
                    else:
                        cover(old, 1)
                nums[idx] = val
                if is_prime[val]:
                    if val in pos:
                        cover(val, -1)
                    pos.setdefault(val, SortedList()).add(idx)
                    cover(val, 1)
            ans.append(tree_max[1])
        return ans
