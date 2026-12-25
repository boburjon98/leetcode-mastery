"""
4107. Count Valid Suffix Sorts I
https://leetcode.com/problems/count-valid-suffix-sorts-i/

Pattern: Multiset check + LCP + longest non-increasing suffix
Time: O(n)  Space: O(n)
Harder twin 4109 embeds nums as a window inside a longer target.

EN:
Sort suffix nums[i..] non-increasing and ask when the whole array equals
target. Multisets of nums and target must match (else 0). Valid i cannot
pass the first mismatch (prefix stays unsorted), and cannot start before
the rightmost ascent in target (sorted suffix cannot contain an ascent).
Answer is the length of that index window (or 0).

UZ:
nums[i..] ni kamayish tartibida saralab, butun massiv target ga teng
bo'ladigan i lar soni. Multisetlar mos kelmasa — 0. i birinchi farqdan
o'tolmaydi (prefiks o'zgarmaydi) va target dagi eng o'ng o'sishdan oldin
boshlanmaydi (saralangan suffix o'sish tutmaydi). Javob — shu indeks
oralig'i uzunligi (yoki 0).
"""

import collections
from typing import List


class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> int:
        cnt: dict[int, int] = collections.defaultdict(int)
        for x in nums:
            cnt[x] += 1
        for x in target:
            cnt[x] -= 1
        if any(v for v in cnt.values()):
            return 0

        right = 0
        while right + 1 < len(nums) and nums[right] == target[right]:
            right += 1

        left = len(nums) - 1
        while left - 1 >= 0 and target[left - 1] >= target[left]:
            left -= 1

        return max(right - left + 1, 0)
