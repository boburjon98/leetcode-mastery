"""
3728. Stable Subarrays With Equal Boundary and Interior Sum
https://leetcode.com/problems/stable-subarrays-with-equal-boundary-and-interior-sum/

Pattern: Prefix sums with delayed left endpoints
Time: O(n)  Space: O(n)
Count subarrays of length at least 3 whose first and last
values both equal the sum of the elements strictly
between them. n ≤ 1e5, values may be negative.

EN:
A stable subarray capacity[l..r] needs r at least l+2,
capacity[l] equal to capacity[r], and the interior sum
equal to capacity[r]. With prefix sums, the interior sum
is pref[r] - pref[l+1], so a matching left end has
capacity[l] equal to capacity[r] and pref[l+1] equal to
pref[r] - capacity[r]. Scan r from left to right. Before
using r as a right end, record every left end that is now
far enough away, which is index r-2, under the pair
(capacity[l], pref[l+1]). Then add how many recorded left
ends match the pair required by r. The delay of two keeps
short subarrays out of the count.

UZ:
Barqaror capacity[l..r] qismmassivida r kamida l+2
bo'lishi, capacity[l] capacity[r] ga teng bo'lishi va
ichki yig'indi capacity[r] ga teng bo'lishi kerak.
Prefiks yig'indilarida ichki yig'indi pref[r] - pref[l+1],
shuning uchun mos chap uch capacity[l] capacity[r] ga va
pref[l+1] pref[r] - capacity[r] ga teng. r ni chapdan
o'ngga yuramiz. r ni o'ng uch qilishdan oldin, endi
yetarlicha uzoq bo'lgan har bir chap uchni, ya'ni r-2
indeksni, (capacity[l], pref[l+1]) juftligi ostida
yozamiz. Keyin r talab qilgan juftlikka mos yozilgan chap
uchlar sonini qo'shamiz. Ikki qadam kechikish qisqa
qismmassivlarni hisobdan chiqaradi.
"""

from typing import List


class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        n = len(capacity)
        pref = [0] * (n + 1)
        for i, x in enumerate(capacity):
            pref[i + 1] = pref[i] + x
        seen = {}
        ans = 0
        for r in range(n):
            if r >= 2:
                l = r - 2
                key = (capacity[l], pref[l + 1])
                seen[key] = seen.get(key, 0) + 1
            ans += seen.get((capacity[r], pref[r] - capacity[r]), 0)
        return ans
