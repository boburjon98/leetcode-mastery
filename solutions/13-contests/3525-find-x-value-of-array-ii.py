"""
3525. Find X Value of Array II
https://leetcode.com/problems/find-x-value-of-array-ii/

Pattern: Segment tree of prefix-product remainder counts
Time: O((n + q log n) * k)  Space: O(n * k)
Each query sets nums[index] to value, drops the prefix before
start, then counts non-empty prefixes of the remaining suffix
whose product is x modulo k. n ≤ 1e5, q ≤ 2e4, k ≤ 5.

EN:
After the prefix drop, the x-value is the number of prefixes of
nums[start..] whose product leaves remainder x modulo k. Keep a
segment tree where each node stores the product of its segment
modulo k and how many prefixes of that segment have each
remainder. Merging left and right copies the left counts, then
adds each right count onto remainder (right remainder * left
product) modulo k. A point update refreshes one leaf and its
ancestors. Each query updates first, then reads the merged
counts of the suffix that starts at start.

UZ:
Prefiks tashlangandan keyin x-qiymat nums[start..] ning
ko'paytmasi k ga bo'lganda x qoldiq beradigan prefikslar soni.
Segment daraxtida har bir tugun o'z oralig'i ko'paytmasining
k moduli va shu oraliq prefikslarining har bir qoldiqdagi
sonini saqlaydi. Chap va o'ngni birlashtirganda chap hisoblar
ko'chiriladi, keyin har bir o'ng hisob (o'ng qoldiq * chap
ko'paytma) ning k moduli qoldig'iga qo'shiladi. Nuqta
yangilanishi bitta barg va uning ajdodlarini yangilaydi. Har
bir so'rov avval yangilaydi, keyin start dan boshlanadigan
suffiksning birlashtirilgan hisobini o'qiydi.
"""

from typing import List


class Solution:
    def resultArray(self, nums: List[int], k: int, queries: List[List[int]]):
        n = len(nums)
        size = 1
        while size < n:
            size *= 2
        prod = [1] * (2 * size)
        cnt = [[0] * k for _ in range(2 * size)]

        def pull(i: int) -> None:
            left = i * 2
            right = left + 1
            prod[i] = prod[left] * prod[right] % k
            row = [0] * k
            for r in range(k):
                row[r] = cnt[left][r]
            pl = prod[left]
            for s in range(k):
                row[(s * pl) % k] += cnt[right][s]
            cnt[i] = row

        for i, v in enumerate(nums):
            r = v % k
            prod[size + i] = r
            cnt[size + i][r] = 1
        for i in range(size - 1, 0, -1):
            pull(i)

        def update(idx: int, val: int) -> None:
            i = size + idx
            r = val % k
            prod[i] = r
            cnt[i] = [0] * k
            cnt[i][r] = 1
            i //= 2
            while i:
                pull(i)
                i //= 2

        def query(start: int) -> List[int]:
            l = start + size
            r = n + size
            left_nodes = []
            right_nodes = []
            while l < r:
                if l & 1:
                    left_nodes.append(l)
                    l += 1
                if r & 1:
                    r -= 1
                    right_nodes.append(r)
                l //= 2
                r //= 2
            cur_prod = 1
            cur_cnt = [0] * k
            for node in left_nodes + right_nodes[::-1]:
                new_cnt = cur_cnt[:]
                for s in range(k):
                    new_cnt[(s * cur_prod) % k] += cnt[node][s]
                cur_cnt = new_cnt
                cur_prod = cur_prod * prod[node] % k
            return cur_cnt

        ans = []
        for index, value, start, x in queries:
            update(index, value)
            ans.append(query(start)[x])
        return ans
