"""
3854. Minimum Operations to Make Array Parity Alternating
https://leetcode.com/problems/minimum-operations-to-make-array-parity-alternating/

Pattern: Two parity plans, then the smallest covering range
Time: O(n log n)  Space: O(n)
Each operation changes one value by 1. The array must alternate
parity, and among arrays reached with exactly the minimum number of
operations the range max - min must be as small as possible.
n ≤ 1e5 and values fit in 32-bit signed range, including negatives.

EN:
There are two alternating patterns: even values on even indices, or
odd values on even indices. A value that already has the required
parity stays fixed when the operation count is minimum. A mismatch
costs one operation and becomes either one smaller or one larger.
Choose the pattern with fewer mismatches, and if both use the same
count keep the smaller range. Range 0 is possible only when every
fixed value is equal and every changed value can become that same
number. Otherwise sort every reachable value with the index that can
produce it, and take the shortest window that covers every index.

UZ:
Ikkita navbatma-navbat naqsh bor: juft indekslarda juft qiymatlar,
yoki juft indekslarda toq qiymatlar. Kerakli juftlikka ega qiymat
eng kam amalda o'zgarmaydi. Mos kelmagan qiymat bitta amal turadi
va birga kamayadi yoki birga oshadi. Kamroq mos kelmaslikka ega
naqshni tanlaymiz; amallar soni teng bo'lsa, kichikroq oraliqni
olamiz. Oraliq 0 faqat barcha o'zgarmas qiymatlar teng bo'lsa va
har bir o'zgargan qiymat shu songa aylana olsa mumkin. Aks holda
har bir yetib boriladigan qiymatni uni hosil qila oladigan indeks
bilan saralaymiz va har bir indeksni qoplaydigan eng qisqa oynani
olamiz.
"""


class Solution:
    def makeParityAlternating(self, nums: list[int]) -> list[int]:
        n = len(nums)
        if n == 1:
            return [0, 0]

        def plan(start_even):
            fixed = []
            flex = []
            ops = 0
            for i, x in enumerate(nums):
                want_even = start_even if i % 2 == 0 else (not start_even)
                if (x % 2 == 0) == want_even:
                    fixed.append(x)
                else:
                    ops += 1
                    flex.append(x)
            return ops, fixed, flex

        plans = [plan(True), plan(False)]
        best_ops = min(p[0] for p in plans)

        def min_range(fixed, flex):
            if not flex and not fixed:
                return 0
            # R = 0
            vals_ok = True
            target = None
            for v in fixed:
                if target is None:
                    target = v
                elif v != target:
                    vals_ok = False
                    break
            if vals_ok:
                for x in flex:
                    opts = (x - 1, x + 1)
                    if target is None:
                        # all flex must share a common option value
                        pass
                    elif target not in opts:
                        vals_ok = False
                if target is None:
                    common = None
                    for x in flex:
                        opts = {x - 1, x + 1}
                        common = opts if common is None else common & opts
                        if not common:
                            break
                    vals_ok = bool(common)
                if vals_ok:
                    return 0

            pts = []
            cid = 0
            for v in fixed:
                pts.append((v, cid))
                cid += 1
            for x in flex:
                pts.append((x - 1, cid))
                pts.append((x + 1, cid))
                cid += 1
            pts.sort()
            cnt = [0] * cid
            covered = 0
            left = 0
            best = None
            for right in range(len(pts)):
                idx = pts[right][1]
                if cnt[idx] == 0:
                    covered += 1
                cnt[idx] += 1
                while covered == cid:
                    span = pts[right][0] - pts[left][0]
                    if best is None or span < best:
                        best = span
                    idx = pts[left][1]
                    cnt[idx] -= 1
                    if cnt[idx] == 0:
                        covered -= 1
                    left += 1
            return best

        best_range = None
        for ops, fixed, flex in plans:
            if ops != best_ops:
                continue
            span = min_range(fixed, flex)
            if best_range is None or span < best_range:
                best_range = span
        return [best_ops, best_range]
