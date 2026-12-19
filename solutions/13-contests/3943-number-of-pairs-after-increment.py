"""
3943. Number of Pairs After Increment
https://leetcode.com/problems/number-of-pairs-after-increment/

Pattern: Freq table + sqrt decomposition (lazy blocks)
Time: O(n + m + q * sqrt(m * n))  Space: O(n + m)
nums1 length ≤ 5; nums2 and queries up to 5e4.

EN:
Type-1 adds val on nums2[x..y]; type-2 counts pairs with nums1[j]+nums2[k]==tot.
Keep nums1 frequencies (tiny). Split nums2 into ~sqrt blocks: each block has a
freq map of base values and a lazy add. Full blocks only bump lazy; partial
blocks rebuild freqs element-wise. A tot-query, for each a in nums1, looks up
(tot-a)-lazy[b] in every block map.

UZ:
1-tur: nums2[x..y] ga val qo'shish; 2-tur: nums1[j]+nums2[k]==tot juftlar.
nums1 chastotalari (juda qisqa). nums2 ni ~sqrt bloklarga: har birida baza
qiymat freq + lazy. To'liq blok — faqat lazy; qisman — elementma-element.
tot so'rovida har a uchun (tot-a)-lazy[b] ni blok xaritalaridan qidiramiz.
"""

import collections
from typing import List


class Solution:
    def numberOfPairs(
        self, nums1: List[int], nums2: List[int], queries: List[List[int]]
    ) -> List[int]:
        def ceil_divide(a: int, b: int) -> int:
            return (a + b - 1) // b

        def update(cnt, left: int, right: int, val: int) -> None:
            for i in range(left, right + 1):
                cnt[nums2[i]] -= 1
                if not cnt[nums2[i]]:
                    del cnt[nums2[i]]
                nums2[i] += val
                cnt[nums2[i]] += 1

        nums2 = nums2[:]
        cnt1: dict[int, int] = collections.defaultdict(int)
        for x in nums1:
            cnt1[x] += 1

        b = int((len(cnt1) * len(nums2)) ** 0.5) + 1
        cnt2 = [
            collections.defaultdict(int) for _ in range(ceil_divide(len(nums2), b))
        ]
        for i in range(len(cnt2)):
            for j in range(i * b, min(i * b + b, len(nums2))):
                cnt2[i][nums2[j]] += 1

        lazy = [0] * len(cnt2)
        result: List[int] = []
        for q in queries:
            if q[0] == 2:
                tot = q[1]
                result.append(
                    sum(
                        cnt2[i].get((tot - x) - lazy[i], 0) * c
                        for x, c in cnt1.items()
                        for i in range(len(cnt2))
                    )
                )
                continue

            x, y, val = q[1], q[2], q[3]
            if x // b == y // b:
                update(cnt2[x // b], x, y, val)
                continue
            update(cnt2[x // b], x, (x // b + 1) * b - 1, val)
            for i in range((x // b) + 1, y // b):
                lazy[i] += val
            update(cnt2[y // b], (y // b) * b, y, val)
        return result
