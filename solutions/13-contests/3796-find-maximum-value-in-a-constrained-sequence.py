"""
3796. Find Maximum Value in a Constrained Sequence
https://leetcode.com/problems/find-maximum-value-in-a-constrained-sequence/

Pattern: Tighten per-index upper bounds from both directions
Time: O(n)  Space: O(n)
Build a sequence of length n with a[0] = 0, non-negative values,
adjacent gaps at most diff[i], and restriction caps. Maximize
the largest value in the sequence. n ≤ 1e5.

EN:
Start every index with a large upper bound, fix a[0] at 0, and
apply each restriction as a cap. Sweep left to right so each
value is at most the previous cap plus the allowed gap. Sweep
right to left the same way, then sweep left to right once more
so the tighter right-side caps flow back. The sequence of these
caps is feasible, and no valid sequence can exceed a cap, so the
answer is the largest cap.

UZ:
Har bir indeksga katta yuqori chegara qo'yamiz, a[0] ni 0 qilib
belgilaymiz va har bir cheklovni shift sifatida qo'llaymiz.
Chapdan o'ngga yurib, har bir qiymat oldingi shift plus ruxsat
etilgan farqdan oshmasligini ta'minlaymiz. O'ngdan chapga ham
xuddi shunday yuramiz, keyin yana chapdan o'ngga yurib, o'ng
tomondagi qattiqroq shiftlarni qaytaramiz. Shu shiftlar
ketma-ketligi yaroqli va hech bir yaroqli ketma-ketlik shiftdan
osha olmaydi, shuning uchun javob eng katta shiftdir.
"""

from typing import List


class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        inf = 10**18
        hi = [inf] * n
        hi[0] = 0
        for idx, max_val in restrictions:
            if max_val < hi[idx]:
                hi[idx] = max_val
        for i in range(1, n):
            hi[i] = min(hi[i], hi[i - 1] + diff[i - 1])
        for i in range(n - 2, -1, -1):
            hi[i] = min(hi[i], hi[i + 1] + diff[i])
        for i in range(1, n):
            hi[i] = min(hi[i], hi[i - 1] + diff[i - 1])
        return max(hi)
