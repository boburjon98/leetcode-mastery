"""
4130. Time Needed to Receive Candy
https://leetcode.com/problems/time-needed-to-receive-candy/

Pattern: Math / queue simulation closed form
Time: O(1)  Space: O(1)

EN:
Children ahead of Bob: C = numChildren + 1. Each bag prefers 8 to kids, 4 to
adults; leftovers spill. Bob is served on bag
t = min(ceil(C/8), ceil((A+C)/12)), bags numbered from 1.
Time = 5*(t-1).

UZ:
Bobdan oldin C = numChildren + 1 bola. Har sumka bolalarga 8, kattalarga 4
beradi; ortiqchasi ikkinchi navbatga o'tadi. Bob
t = min(ceil(C/8), ceil((A+C)/12)) chipta (1-dan). Vaqt = 5*(t-1).
"""


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        return (
            5
            * min(
                (numChildren + 8) // 8,
                (numAdults + numChildren + 12) // 12,
            )
            - 5
        )
