"""
3624. Number of Integers With Popcount-Depth Equal to K II
https://leetcode.com/problems/number-of-integers-with-popcount-depth-equal-to-k-ii/

Pattern: One Fenwick tree per popcount depth, with point updates
Time: O((n + q) log n)  Space: O(n)
Popcount-depth is how many times x is replaced by its bit count
before it becomes 1. Queries count a depth on a range or replace
one value. n, q ≤ 1e5, nums[i] ≤ 1e15, k ≤ 5.

EN:
For nums[i] ≤ 1e15 the popcount is at most 50, so the depth is at
most 4. Keep one Fenwick tree for each depth from 0 through 5.
Building the trees records the depth of every nums[i]. A range
query for depth k returns 0 when k > 5; otherwise it subtracts the
prefix count before l from the prefix count through r. An update
removes the old depth at idx, recomputes the depth of the new
value, and adds that depth back.

UZ:
nums[i] ≤ 1e15 bo'lganda popcount ko'pi bilan 50, shuning uchun
chuqurlik ko'pi bilan 4. 0 dan 5 gacha har bir chuqurlik uchun
bitta Fenwick daraxti saqlanadi. Daraxtlarni qurish har bir
nums[i] chuqurligini yozadi. k chuqurlikdagi oraliq so'rovi k > 5
bo'lsa 0 qaytaradi; aks holda r gacha bo'lgan prefiks sondan l
dan oldingi prefiks sonni ayiradi. Yangilash idx dagi eski
chuqurlikni olib tashlaydi, yangi qiymat chuqurligini qayta
hisoblaydi va shu chuqurlikni qayta qo'shadi.
"""

from typing import List


class Solution:
    def popcountDepth(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        def depth(x: int) -> int:
            d = 0
            while x != 1:
                x = x.bit_count()
                d += 1
            return d

        n = len(nums)
        bits = [[0] * (n + 1) for _ in range(6)]

        def add(k: int, i: int, v: int) -> None:
            i += 1
            b = bits[k]
            while i <= n:
                b[i] += v
                i += i & -i

        def pref(k: int, i: int) -> int:
            i += 1
            s = 0
            b = bits[k]
            while i:
                s += b[i]
                i -= i & -i
            return s

        dep = [0] * n
        for i, x in enumerate(nums):
            dep[i] = depth(x)
            add(dep[i], i, 1)

        ans = []
        for q in queries:
            if q[0] == 1:
                l, r, k = q[1], q[2], q[3]
                if k > 5:
                    ans.append(0)
                else:
                    s = pref(k, r)
                    if l:
                        s -= pref(k, l - 1)
                    ans.append(s)
            else:
                idx, val = q[1], q[2]
                add(dep[idx], idx, -1)
                dep[idx] = depth(val)
                add(dep[idx], idx, 1)
        return ans
