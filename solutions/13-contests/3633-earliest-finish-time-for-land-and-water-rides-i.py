"""
3633. Earliest Finish Time for Land and Water Rides I
https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-i/

Pattern: Try every land and water pair in both orders
Time: O(n * m)  Space: O(1)
The tourist rides exactly one land attraction and one water
attraction, in either order. n, m ≤ 100.

EN:
For every land ride and every water ride, compute both orders.
A ride starts at the later of its opening time and the moment
the previous ride finishes, then lasts for its duration. The
finish time of the second ride is the plan's finish time. Keep
the earliest finish time over every pair and both orders.

UZ:
Har bir quruqlik va suv attraksioni uchun ikkala tartibni
hisoblaymiz. Attraksion ochilish vaqti va oldingi attraksion
tugagan paytning kechroqida boshlanadi, so'ng o'z davomiyligicha
davom etadi. Ikkinchi attraksionning tugash vaqti rejaning tugash
vaqtidir. Har bir juftlik va ikkala tartib bo'yicha eng erta
tugash vaqtini saqlaymiz.
"""

from typing import List


class Solution:
    def earliestFinishTime(
        self,
        landStartTime: List[int],
        landDuration: List[int],
        waterStartTime: List[int],
        waterDuration: List[int],
    ) -> int:
        ans = 10**18
        for ls, ld in zip(landStartTime, landDuration):
            land_done = ls + ld
            for ws, wd in zip(waterStartTime, waterDuration):
                water_done = ws + wd
                ans = min(ans, max(land_done, ws) + wd)
                ans = min(ans, max(water_done, ls) + ld)
        return ans
