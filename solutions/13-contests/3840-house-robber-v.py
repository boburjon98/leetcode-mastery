"""
3840. House Robber V
https://leetcode.com/problems/house-robber-v/

Pattern: House robber DP with a same-color adjacency ban
Time: O(n)  Space: O(1)
Two adjacent houses cannot both be robbed when they share a color.
Different colors may both be robbed. n ≤ 1e5.

EN:
Keep the best amount through the previous house and through the
house before that. For the current house, robbing it adds its money
to the previous best when the colors differ, because the previous
house may also have been robbed. When the colors match, the current
house can only follow the best amount from two houses back. The
current best is the larger of skipping this house and taking that
robbery. After the last house, that running best is the answer.

UZ:
Oldingi uy orqali va undan oldingi uy orqali eng yaxshi miqdorni
saqlaymiz. Joriy uy uchun, ranglar farq qilsa, uni o'g'irlash uning
pulini oldingi eng yaxshi miqdorga qo'shadi, chunki oldingi uy ham
o'g'irlangan bo'lishi mumkin. Ranglar bir xil bo'lsa, joriy uy faqat
ikki uy oldingi eng yaxshi miqdorga ergashishi mumkin. Joriy eng
yaxshi miqdor shu uyni o'tkazib yuborish va shu o'g'rilikni olishning
kattarog'idir. Oxirgi uydan keyin shu yuguruvchi eng yaxshi miqdor
javobdir.
"""


class Solution:
    def rob(self, nums: list[int], colors: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        prev2 = 0
        prev1 = nums[0]
        for i in range(1, n):
            if colors[i] != colors[i - 1]:
                take = nums[i] + prev1
            else:
                take = nums[i] + prev2
            cur = prev1 if prev1 > take else take
            prev2, prev1 = prev1, cur
        return prev1
