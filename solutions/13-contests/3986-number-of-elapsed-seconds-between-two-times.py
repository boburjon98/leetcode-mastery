"""
3986. Number of Elapsed Seconds Between Two Times
https://leetcode.com/problems/number-of-elapsed-seconds-between-two-times/

Pattern: Convert HH:MM:SS to seconds, then subtract
Time: O(1)  Space: O(1)
Return how many seconds elapse from startTime to endTime.
Both times use the format HH:MM:SS, and endTime is not earlier.

EN:
Split each time into hours, minutes, and seconds. Convert it to
seconds since midnight with hours * 3600 + minutes * 60 + seconds.
The elapsed time is the end value minus the start value.

UZ:
Har bir vaqtni soat, daqiqa va soniyaga ajratamiz. Uni yarim
tundan beri o'tgan soniyaga soat * 3600 + daqiqa * 60 + soniya
bilan aylantiramiz. O'tgan vaqt oxirgi qiymatdan boshlang'ich
qiymatni ayirishdir.
"""


class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def sec(t: str) -> int:
            h, m, s = map(int, t.split(":"))
            return h * 3600 + m * 60 + s

        return sec(endTime) - sec(startTime)
