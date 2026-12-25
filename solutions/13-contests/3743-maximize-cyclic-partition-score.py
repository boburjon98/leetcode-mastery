"""
3743. Maximize Cyclic Partition Score
https://leetcode.com/problems/maximize-cyclic-partition-score/

Pattern: Cyclic cut at a minimum, then range-partition DP
Time: O(k · n)  Space: O(n)
Partition a cyclic array into at most k contiguous parts and maximize
the sum of part ranges. n ≤ 1000, so a linear DP per cut is enough.

EN:
A cyclic partition has a cut. Cutting the cycle at a global minimum,
or just after it, turns the problem into a linear partition of the
rotated array. For each rotation, dp[j] is the best score that covers
the first j elements. The next part ending at j can extend a previous
part or start fresh. The range of a part is its maximum minus its
minimum, so two running values are enough: the best previous score
minus the part minimum, and the best previous score plus the part
maximum. After each allowed part count, keep the score that covers the
whole rotation, and return the best score over both cuts and over every
part count up to k.

UZ:
Siklik bo'linishning kesimi bor. Siklni global minimumda yoki undan
keyin kesish masalani aylantirilgan massivning chiziqli bo'linishiga
aylantiradi. Har aylanish uchun dp[j] birinchi j elementni qoplaydigan
eng yaxshi ball. j da tugaydigan keyingi qism oldingi qismni
uzaytirishi yoki yangidan boshlanishi mumkin. Qism oralig'i uning
maksimumi minus minimumi, shuning uchun ikki yuguruvchi qiymat yetadi:
oldingi eng yaxshi ball minus qism minimumi va oldingi eng yaxshi ball
plus qism maksimumi. Har ruxsat etilgan qism sonidan keyin butun
aylanishni qoplaydigan ballni saqlaymiz va ikkala kesim hamda k gacha
har qism soni bo'yicha eng yaxshi ballni qaytaramiz.
"""


class Solution:
    def maximumScore(self, nums: list[int], k: int) -> int:
        n = len(nums)
        NEG = -10**30

        def solve(base: int) -> int:
            dp = [0] * (n + 1)
            result = 0
            for i in range(k):
                new_dp = [NEG] * (n + 1)
                x = NEG
                y = NEG
                for j in range(i, n):
                    val = nums[(base + j) % n]
                    x = max(x, dp[j] - val)
                    y = max(y, dp[j] + val)
                    new_dp[j + 1] = max(new_dp[j], x + val, y - val)
                dp = new_dp
                result = max(result, dp[-1])
            return result

        i = nums.index(min(nums))
        return max(solve(i), solve((i + 1) % n))
