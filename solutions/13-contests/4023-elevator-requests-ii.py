"""
4023. Elevator Requests II
https://leetcode.com/problems/elevator-requests-ii/

Pattern: Sort + interval DP (expand left/right endpoints)
Time: O(m^2)  Space: O(m)
m = |requests| ≤ 1500; n can be 1e9 (unused beyond floors).

EN:
Penalty rises by (unfulfilled count) each second while the elevator moves.
After visiting a contiguous sorted span of request floors, everything inside
is done — so state is the current [L,R] interval plus whether we stand at L
or R. Insert start if missing, begin at that singleton. Expand one floor
outward: cost = distance × remaining requests. Answer is the min cost of the
full interval at either endpoint.

UZ:
Har soniyada jarima = hali bajarilmagan so'rovlar soni. Saralangan so'rov
oralig'ini ziyorat qilgach, ichidagilar tayyor — holat [L,R] + qaysi uchda
turganimiz. start yo'q bo'lsa qo'shamiz, shu nuqtadan boshlaymiz. Bir qavat
chap/o'ngga: masofa × qolgan so'rovlar. Javob — to'liq oralig'ning eng
arzon yakuni.
"""

from typing import List


class Solution:
    def elevatorRequests(self, n: int, start: int, requests: List[int]) -> int:
        inf = float("inf")
        requests = list(set(requests))
        if start not in requests:
            requests.append(start)
        requests.sort()
        k = requests.index(start)
        m = len(requests)
        # dp[0][i] = cost for interval starting at i (left endpoint)
        # dp[1][j] = cost for interval ending at j (right endpoint)
        dp = [[inf] * m for _ in range(2)]
        dp[0][k] = dp[1][k] = 0
        for length in range(1, m):
            new_dp = [[inf] * m for _ in range(2)]
            for i in range(max(k - length + 1, 0), min(m - length, k) + 1):
                j = i + (length - 1)
                rem = m - length
                if i - 1 >= 0:
                    new_dp[0][i - 1] = min(
                        new_dp[0][i - 1],
                        dp[0][i] + (requests[i] - requests[i - 1]) * rem,
                        dp[1][j] + (requests[j] - requests[i - 1]) * rem,
                    )
                if j + 1 < m:
                    new_dp[1][j + 1] = min(
                        new_dp[1][j + 1],
                        dp[0][i] + (requests[j + 1] - requests[i]) * rem,
                        dp[1][j] + (requests[j + 1] - requests[j]) * rem,
                    )
            dp = new_dp
        return int(min(dp[0][0], dp[1][-1]))
