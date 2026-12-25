"""
3761. Minimum Absolute Distance Between Mirror Pairs
https://leetcode.com/problems/minimum-absolute-distance-between-mirror-pairs/

Pattern: One pass, last index of each reversed value
Time: O(n * d)  Space: O(n)
A mirror pair is i < j with reverse(nums[i]) == nums[j].
Return the minimum j - i, or -1 if no such pair exists.
n ≤ 1e5, nums[i] ≤ 1e9.

EN:
Walk left to right. Before recording the current value, check
whether an earlier index reversed to this value; the latest
such index gives the closest pair ending here. Then store the
current index under the reverse of the current value, so a
later cell can match it. Leading zeros drop when reversing,
which int(str(x)[::-1]) already does.

UZ:
Chapdan o'ngga yuramiz. Joriy qiymatni yozishdan oldin, oldingi
indeks shu qiymatga teskari aylanganini tekshiramiz; eng oxirgi
shunday indeks shu yerda tugaydigan eng yaqin juftlikni beradi.
Keyin joriy indeksni joriy qiymatning teskarisi ostida saqlaymiz,
shunda keyingi katak unga mos kelishi mumkin. Teskari aylantirishda
boshidagi nollar tushadi; int(str(x)[::-1]) buni allaqachon qiladi.
"""

from typing import List


class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:
        def rev(x: int) -> int:
            return int(str(x)[::-1])

        last = {}
        ans = -1
        for j, y in enumerate(nums):
            if y in last:
                dist = j - last[y]
                if ans == -1 or dist < ans:
                    ans = dist
            last[rev(y)] = j
        return ans
