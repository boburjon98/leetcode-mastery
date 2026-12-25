"""
4020. Elevator Requests I
https://leetcode.com/problems/elevator-requests-i/

Pattern: Serve floors in order and add each travel distance
Time: O(m)  Space: O(1)
The elevator starts at floor 0 and moves one floor per second.
Serve requests in the given order and return the total seconds.
1 ≤ n ≤ 100, 1 ≤ requests.length ≤ 100.

EN:
Start at floor 0 with time 0. For each request, add the absolute
distance from the current floor, then move the elevator to that
floor. A request on the current floor adds nothing. The sum of
those distances is the total time.

UZ:
0-qavatdan, vaqt 0 dan boshlaymiz. Har bir so'rov uchun joriy
qavatdan mutlaq masofani qo'shamiz, keyin liftni shu qavatga
o'tkazamiz. Joriy qavatdagi so'rov hech narsa qo'shmaydi. Shu
masofalar yig'indisi umumiy vaqt.
"""

from typing import List


class Solution:
    def elevatorRequests(self, n: int, requests: List[int]) -> int:
        cur = 0
        t = 0
        for f in requests:
            t += abs(f - cur)
            cur = f
        return t
