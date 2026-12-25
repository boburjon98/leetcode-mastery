"""
3480. Maximize Subarrays After Removing One Conflicting Pair
https://leetcode.com/problems/maximize-subarrays-after-removing-one-conflicting-pair/

Pattern: Prefix best left bounds, then one-pair removal gain
Time: O(n log n + m log n)  Space: O(n + m)
nums is 1..n. Remove exactly one conflicting pair, then count
subarrays that avoid every remaining pair. Return the maximum
such count. n ≤ 1e5, m ≤ 2n.

EN:
Normalize each pair so the left endpoint is smaller and group
left endpoints by right endpoint. Scan right endpoints while
keeping the strictest and second-strictest left bounds. The
base answer is the sum of r - best1[r]. When a pair is the
unique strictest bound at its right endpoint, binary search
the longest suffix where it stays uniquely strictest. Removing
it drops those positions to best2, and the gain is read from
a prefix of best2. Take base plus the largest gain.

UZ:
Har bir juftni chap uchi kichikroq bo'ladigan qilib normallashtirib,
chap uchlarni o'ng uch bo'yicha guruhlaymiz. O'ng uchlarni skan
qilib, eng qattiq va ikkinchi qattiq chap chegaralarni saqlaymiz.
Asosiy javob r - best1[r] yig'indisidir. Juft o'z o'ng uchida
yagona eng qattiq chegara bo'lsa, u yagona qattiqligicha qoladigan
eng uzun suffiksni ikkilik qidiruv bilan topamiz. Uni olib
tashlash shu pozitsiyalarni best2 ga tushiradi va foyda best2
prefiksidan o'qiladi. Asosiy qiymatga eng katta foydani qo'shamiz.
"""

from typing import List


class Solution:
    def maxSubarrays(self, n: int, conflictingPairs: List[List[int]]) -> int:
        pairs = []
        by_right = [[] for _ in range(n + 1)]
        for a, b in conflictingPairs:
            if a > b:
                a, b = b, a
            pairs.append((a, b))
            by_right[b].append(a)

        best1 = [0] * (n + 1)
        best2 = [0] * (n + 1)
        cnt1 = [0] * (n + 1)
        cur1 = 0
        cur2 = 0
        curc = 0
        base = 0
        for r in range(1, n + 1):
            for a in by_right[r]:
                if a > cur1:
                    cur2 = cur1
                    cur1 = a
                    curc = 1
                elif a == cur1:
                    curc += 1
                elif a > cur2:
                    cur2 = a
            best1[r] = cur1
            best2[r] = cur2
            cnt1[r] = curc
            base += r - cur1

        pref = [0] * (n + 1)
        for r in range(1, n + 1):
            pref[r] = pref[r - 1] + best2[r]

        extra = 0
        for a, b in pairs:
            if best1[b] != a or cnt1[b] != 1:
                continue
            lo, hi = b, n
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if best1[mid] == a and cnt1[mid] == 1:
                    lo = mid
                else:
                    hi = mid - 1
            gain = (lo - b + 1) * a - (pref[lo] - pref[b - 1])
            if gain > extra:
                extra = gain
        return base + extra
