"""
3762. Minimum Operations to Equalize Subarrays
https://leetcode.com/problems/minimum-operations-to-equalize-subarrays/

Pattern: Residue sparse table plus range median cost
Time: O(n log n + (n + q) sqrt(n) log U)  Space: O(n log n)
Each operation changes one element by exactly k, so a subarray can
become equal only when every value has the same remainder modulo k.
n, q ≤ 4e4.

EN:
Store each value as remainder nums[i] % k and quotient nums[i] // k.
A sparse table on the remainders answers whether a query range has
one common remainder: the range minimum must equal the range maximum.
If the remainders differ, the query is impossible and the answer is
-1. Otherwise every operation changes a quotient by 1, and the
cheapest common value is a median of the quotients in the range. The
operation count is the sum of absolute deviations from that median.
Square-root blocks of sorted quotients answer each median and each
deviation sum without sorting the range on every query.

UZ:
Har qiymatni qoldiq nums[i] % k va bo'linma nums[i] // k qilib
saqlaymiz. Qoldiqlar ustidagi siyrak jadval so'rov oralig'ida bitta
umumiy qoldiq bor-yo'qligini aytadi: oraliq minimumi maksimumiga
teng bo'lishi kerak. Qoldiqlar farq qilsa, so'rov mumkin emas va
javob -1. Aks holda har amal bo'linmani 1 ga o'zgartiradi va eng
arzon umumiy qiymat oralikdagi bo'linmalar medianasidir. Amallar
soni shu medianadan absolyut chetlanishlar yig'indisidir. Saralangan
bo'linmalarning kvadrat ildiz bloklari har medianani va har
chetlanish yig'indisini har so'rovda oraliqni qayta saralamasdan
topadi.
"""

import bisect


class Solution:
    def minOperations(self, nums: list[int], k: int, queries: list[list[int]]) -> list[int]:
        n = len(nums)
        rem = [x % k for x in nums]
        vals = [x // k for x in nums]

        # sparse table for remainder min/max, to test equal residue on a range
        lg = [0] * (n + 1)
        for i in range(2, n + 1):
            lg[i] = lg[i >> 1] + 1
        rmin = [rem[:]]
        rmax = [rem[:]]
        j = 1
        while (1 << j) <= n:
            span = 1 << j
            half = span >> 1
            prev_min = rmin[-1]
            prev_max = rmax[-1]
            cur_min = [0] * (n - span + 1)
            cur_max = [0] * (n - span + 1)
            for i in range(n - span + 1):
                a = prev_min[i]
                b = prev_min[i + half]
                cur_min[i] = a if a <= b else b
                a = prev_max[i]
                b = prev_max[i + half]
                cur_max[i] = a if a >= b else b
            rmin.append(cur_min)
            rmax.append(cur_max)
            j += 1

        def same_residue(l, r):
            p = lg[r - l + 1]
            mn = rmin[p][l]
            mn2 = rmin[p][r - (1 << p) + 1]
            if mn2 < mn:
                mn = mn2
            mx = rmax[p][l]
            mx2 = rmax[p][r - (1 << p) + 1]
            if mx2 > mx:
                mx = mx2
            return mn - mx

        # median absolute deviation of the quotients on each feasible range
        block = max(1, int(n ** 0.5))
        nb = (n + block - 1) // block
        blocks = []
        prefs = []
        for b in range(nb):
            lo = b * block
            hi = min(n, lo + block)
            chunk = sorted(vals[lo:hi])
            pref = [0]
            for x in chunk:
                pref.append(pref[-1] + x)
            blocks.append(chunk)
            prefs.append(pref)
        uniq = sorted(set(vals))

        def count_sum_lt(l, r, x):
            cnt = 0
            sm = 0
            i = l
            while i <= r and i % block != 0:
                if vals[i] < x:
                    cnt += 1
                    sm += vals[i]
                i += 1
            while i + block - 1 <= r:
                b = i // block
                p = bisect.bisect_left(blocks[b], x)
                cnt += p
                sm += prefs[b][p]
                i += block
            while i <= r:
                if vals[i] < x:
                    cnt += 1
                    sm += vals[i]
                i += 1
            return cnt, sm

        def median_cost(l, r):
            length = r - l + 1
            need = (length + 1) // 2
            lo, hi = 0, len(uniq) - 1
            while lo < hi:
                mid = (lo + hi) // 2
                cnt, _ = count_sum_lt(l, r, uniq[mid] + 1)
                if cnt >= need:
                    hi = mid
                else:
                    lo = mid + 1
            med = uniq[lo]
            left_cnt, left_sum = count_sum_lt(l, r, med)
            _, total = count_sum_lt(l, r, 10**18)
            le_cnt, le_sum = count_sum_lt(l, r, med + 1)
            gt_cnt = length - le_cnt
            gt_sum = total - le_sum
            return (med * left_cnt - left_sum) + (gt_sum - med * gt_cnt)

        ans = []
        for l, r in queries:
            if same_residue(l, r) != 0:
                ans.append(-1)
            else:
                ans.append(median_cost(l, r))
        return ans
