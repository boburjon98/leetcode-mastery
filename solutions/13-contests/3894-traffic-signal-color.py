"""
3894. Traffic Signal Color
https://leetcode.com/problems/traffic-signal-color/

Pattern: Map the timer onto the stated signal rules
Time: O(1)  Space: O(1)
timer is the remaining seconds on a traffic signal. Return
Green, Orange, Red, or Invalid. 0 ≤ timer ≤ 1000.

EN:
A timer of 0 means Green. A timer of 30 means Orange. A timer
strictly above 30 and at most 90 means Red. Any other value is
Invalid.

UZ:
Taymer 0 bo'lsa Green. Taymer 30 bo'lsa Orange. Taymer 30 dan
qat'iy katta va ko'pi bilan 90 bo'lsa Red. Boshqa har qanday
qiymat Invalid.
"""


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
