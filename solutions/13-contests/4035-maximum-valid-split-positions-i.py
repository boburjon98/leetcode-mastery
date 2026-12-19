"""
4035. Maximum Valid Split Positions I
https://leetcode.com/problems/maximum-valid-split-positions-i/

Pattern: Prefix and suffix GCD after one deletion
Time: O(n² log A)  Space: O(n)
After deleting at most one element, maximize splits where the left and
right GCDs match. n ≤ 1000, so recomputing every deletion is enough.

EN:
A split is valid when the GCD of the prefix equals the GCD of the
suffix. For a fixed array, build prefix GCDs from the left and suffix
GCDs from the right, then count the indices where those two values
agree. An array of length at most 1 has no split.

The score with no deletion is one candidate. Then delete each index in
turn, score the remaining array, and keep the maximum. Each score is
linear, and there are n deletions, which fits n ≤ 1000.

UZ:
Prefiks GCD suffiks GCD ga teng bo'lsa, bo'linish yaroqli. Berilgan
massiv uchun chapdan prefiks GCD va o'ngdan suffiks GCD quramiz,
keyin bu ikki qiymat mos kelgan indekslarni sanaymiz. Uzunligi
ko'pi bilan 1 bo'lgan massivda bo'linish yo'q.

O'chirishsiz ball bitta nomzod. Keyin har indeksni navbat bilan
o'chirib, qolgan massiv ballini hisoblaymiz va maksimumni saqlaymiz.
Har ball chiziqli, o'chirishlar soni n, bu n ≤ 1000 uchun yetadi.
"""

import math


class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        def score(arr: list[int]) -> int:
            m = len(arr)
            if m <= 1:
                return 0
            pref = [0] * m
            suf = [0] * m
            pref[0] = arr[0]
            for i in range(1, m):
                pref[i] = math.gcd(pref[i - 1], arr[i])
            suf[m - 1] = arr[m - 1]
            for i in range(m - 2, -1, -1):
                suf[i] = math.gcd(suf[i + 1], arr[i])
            return sum(1 for i in range(m - 1) if pref[i] == suf[i + 1])

        best = score(nums)
        for i in range(len(nums)):
            best = max(best, score(nums[:i] + nums[i + 1 :]))
        return best
