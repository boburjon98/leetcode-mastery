"""
3357. Minimize the Maximum Adjacent Element Difference
https://leetcode.com/problems/minimize-the-maximum-adjacent-element-difference/

Pattern: Binary search the difference, then place two replacement values
Time: O(n log A)  Space: O(n)
Replace every -1 with one of two chosen positive integers x and y.
Minimize the maximum absolute difference between adjacent elements.
n ≤ 1e5, known values ≤ 1e9.

EN:
Binary search the smallest feasible maximum difference D. D is
impossible when two neighboring known values already differ by
more than D. Otherwise every known value that touches a missing
cell must be coverable by x or y. The useful anchors are the
smallest and largest such known values, shifted by D and clamped
to stay positive. For each candidate pair, every missing cell
keeps the anchors that stay within D of its known neighbors, and
each missing run is checked so neighboring replacements also
differ by at most D. The smallest D that admits some pair is the
answer.

UZ:
Eng kichik yaroqli maksimal farq D ni ikkilik qidiruv bilan
topamiz. Ikki qo'shni ma'lum qiymat allaqachon D dan ko'proq
farq qilsa, D mumkin emas. Aks holda yo'q katakka tegib turgan
har bir ma'lum qiymat x yoki y bilan qoplanishi kerak. Foydali
tayanchlar shu ma'lum qiymatlarning eng kichigi va eng kattasi
bo'lib, D ga siljitiladi va musbat qolishi uchun cheklanadi.
Har bir nomzod juftlik uchun har bir yo'q katak ma'lum
qo'shnilaridan D ichida qoladigan tayanchlarni saqlaydi va har
bir yo'q oraliq qo'shni almashtirishlar ham ko'pi bilan D farq
qilishini tekshiradi. Biror juftlikni qabul qiladigan eng kichik
D javobdir.
"""

from typing import List
import bisect


class Solution:
    def minDifference(self, nums: List[int]) -> int:
        def known_ok(D):
            for a, b in zip(nums, nums[1:]):
                if a != -1 and b != -1 and abs(a - b) > D:
                    return False
            return True

        def feasible(D: int) -> bool:
            if not known_ok(D):
                return False
            n = len(nums)
            borders = []
            for i, v in enumerate(nums):
                if v == -1:
                    continue
                if (i > 0 and nums[i - 1] == -1) or (i + 1 < n and nums[i + 1] == -1):
                    borders.append(v)
            if not borders:
                return True
            mn, mx = min(borders), max(borders)
            anchors = []
            for v in (mn + D, max(1, mn - D), max(1, mx - D), mx + D, mn, mx):
                if v >= 1 and v not in anchors:
                    anchors.append(v)

            def can_place(x: int, y: int) -> bool:
                choice = []
                for i, v in enumerate(nums):
                    if v != -1:
                        choice.append(None)
                        continue
                    opts = []
                    for cand in (x, y):
                        ok = True
                        if i > 0 and nums[i - 1] != -1 and abs(cand - nums[i - 1]) > D:
                            ok = False
                        if i + 1 < n and nums[i + 1] != -1 and abs(cand - nums[i + 1]) > D:
                            ok = False
                        if ok and cand not in opts:
                            opts.append(cand)
                    if not opts:
                        return False
                    choice.append(opts)
                i = 0
                while i < n:
                    if nums[i] != -1:
                        i += 1
                        continue
                    j = i
                    while j < n and nums[j] == -1:
                        j += 1
                    prev = set(choice[i])
                    for k in range(i + 1, j):
                        nxt = set()
                        for cand in choice[k]:
                            if any(abs(cand - p) <= D for p in prev):
                                nxt.add(cand)
                        if not nxt:
                            return False
                        prev = nxt
                    i = j
                return True

            for x in anchors:
                for y in anchors:
                    if can_place(x, y):
                        return True
            return False

        return bisect.bisect_left(range(10**9 + 1), True, key=feasible)
