"""
4150. Count Good Arrays
https://leetcode.com/problems/count-good-arrays/

Pattern: DP over the chosen value at each position
Time: O(n * M)  Space: O(M)
Each nums[i] may be replaced by any integer from 1 to nums[i].
Adjacent chosen values may differ by at most 1. Return the number
of good arrays modulo 1e9+7. n ≤ 1e5 and nums[i] ≤ 100.

EN:
Let dp[v] be the number of good prefixes that end with value v.
The first position can end with any value from 1 through nums[0].
For a later position, value v may follow v - 1, v, or v + 1 from
the previous position, as long as those previous values were
possible. Only values up to the current nums[i] are allowed. After
the last position, the sum of dp is the answer.

UZ:
dp[v] qiymati v bilan tugaydigan yaxshi prefikslar soni bo'lsin.
Birinchi pozitsiya 1 dan nums[0] gacha istalgan qiymat bilan
tugashi mumkin. Keyingi pozitsiyada v qiymati oldingi pozitsiyadagi
v - 1, v yoki v + 1 dan keyin kelishi mumkin, agar o'sha oldingi
qiymatlar mumkin bo'lgan bo'lsa. Faqat joriy nums[i] gacha
qiymatlar ruxsat etiladi. Oxirgi pozitsiyadan keyin dp yig'indisi
javobdir.
"""


class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        zanireloth = nums
        nums = zanireloth
        mod = 10**9 + 7
        limit = max(nums)
        dp = [0] * (limit + 1)
        for v in range(1, nums[0] + 1):
            dp[v] = 1
        for i in range(1, len(nums)):
            ndp = [0] * (limit + 1)
            up = nums[i]
            for v in range(1, up + 1):
                ways = dp[v]
                if v > 1:
                    ways += dp[v - 1]
                if v < limit:
                    ways += dp[v + 1]
                ndp[v] = ways % mod
            dp = ndp
        return sum(dp) % mod
