"""
3538. Merge Operations for Minimum Travel Time
https://leetcode.com/problems/merge-operations-for-minimum-travel-time/

Pattern: DP over kept signs, previous kept sign, and removals
Time: O(n^3 * k)  Space: O(n^2 * k)
Exactly k interior signs are removed. A merge adds a removed
sign's time onto the next surviving sign. n ≤ 50, k ≤ 10.

EN:
Keep the first and last signs and choose the surviving interior
signs. dp[prev][i][r] is the minimum cost to stand at kept sign i
after removing r signs, when the previous kept sign was prev. The
rate leaving i is time[0] at the start, and otherwise the sum of
times from the sign after prev through i, because every removed
sign between them merged its time into i. The next kept sign j
adds (position[j] - position[i]) * rate and removes the j - i - 1
signs between them. The answer is the minimum cost of reaching
sign n - 1 with exactly k removals.

UZ:
Birinchi va oxirgi belgilarni saqlaymiz va qoladigan ichki
belgilarni tanlaymiz. dp[prev][i][r] — oldingi saqlangan belgi
prev bo'lganda, r ta belgi olib tashlangach i belgisida turishning
eng kichik narxi. i dan chiqish tezligi boshida time[0], aks holda
prev dan keyingi belgidan i gacha bo'lgan vaqtlar yig'indisi,
chunki oradagi har bir olib tashlangan belgi o'z vaqtini i ga
qo'shgan. Keyingi saqlangan belgi j narxga
(position[j] - position[i]) * rate qo'shadi va oradagi j - i - 1
belgini olib tashlaydi. Javob — aynan k ta olib tashlash bilan
n - 1 belgisiga yetishning eng kichik narxi.
"""

from typing import List


class Solution:
    def minTravelTime(self, l: int, n: int, k: int, position: List[int], time: List[int]) -> int:
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + time[i]

        def seg_sum(a, b):
            return pref[b + 1] - pref[a]

        INF = 10**18
        # dp[prev][i][r] min cost to stand at kept sign i, previous kept sign prev, r removals
        dp = [[[INF] * (k + 1) for _ in range(n)] for _ in range(n)]
        dp[0][0][0] = 0
        for i in range(n - 1):
            for prev in range(i + 1):
                for r in range(k + 1):
                    cur = dp[prev][i][r]
                    if cur == INF:
                        continue
                    rate = time[0] if i == 0 else seg_sum(prev + 1, i)
                    for j in range(i + 1, n):
                        nr = r + (j - i - 1)
                        if nr > k:
                            break
                        cost = cur + (position[j] - position[i]) * rate
                        if cost < dp[i][j][nr]:
                            dp[i][j][nr] = cost
        ans = INF
        for prev in range(n - 1):
            ans = min(ans, dp[prev][n - 1][k])
        return ans
