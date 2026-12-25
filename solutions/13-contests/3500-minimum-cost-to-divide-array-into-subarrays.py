"""
3500. Minimum Cost to Divide Array Into Subarrays
https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

Pattern: Prefix sums and DP over prefix length and part count
Time: O(n^3)  Space: O(n^2)
The t-th subarray nums[l..r] costs
(nums[0] + ... + nums[r] + k * t) * (cost[l] + ... + cost[r]).
Return the minimum cost of any division. n ≤ 1000.

EN:
Build prefix sums of nums and cost. Let dp[i][t] be the minimum
cost to split the first i elements into exactly t subarrays.
The last subarray starts after some prefix j and is the t-th
part, so its multiplier is the nums prefix through i plus k * t,
and its cost sum is the cost prefix difference. Try every valid
j and keep the cheapest split. The answer is the minimum of
dp[n][t] over every positive part count t.

UZ:
nums va cost prefiks yig'indilarini quramiz. dp[i][t] birinchi
i ta elementni aynan t ta qism massivga bo'lishning eng kichik
narxi. Oxirgi qism biror j prefiksdan keyin boshlanadi va t-qism
bo'ladi, shuning uchun ko'paytuvchi i gacha nums prefiksi plus
k * t, narx yig'indisi esa cost prefiks ayirmasi. Har bir yaroqli
j ni sinab, eng arzon bo'linishni saqlaymiz. Javob musbat t lar
bo'yicha dp[n][t] ning minimumi.
"""

from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
        inf = 10**30
        dp = [[inf] * (n + 1) for _ in range(n + 1)]
        dp[0][0] = 0
        for i in range(1, n + 1):
            for t in range(1, i + 1):
                add = pref_num[i] + k * t
                best = inf
                for j in range(t - 1, i):
                    if dp[j][t - 1] < inf:
                        cand = dp[j][t - 1] + add * (pref_cost[i] - pref_cost[j])
                        if cand < best:
                            best = cand
                dp[i][t] = best
        return min(dp[n][1:])
