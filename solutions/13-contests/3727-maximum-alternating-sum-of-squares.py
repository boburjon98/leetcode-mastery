"""
3727. Maximum Alternating Sum of Squares
https://leetcode.com/problems/maximum-alternating-sum-of-squares/

Pattern: Place the largest squares on the positive positions
Time: O(n log n)  Space: O(n)
Rearrange nums to maximize arr[0]^2 - arr[1]^2 + arr[2]^2 - ...
n ≤ 1e5.

EN:
Squaring removes every sign, so only the magnitudes matter.
After a rearrangement, the even indices are added and the odd
indices are subtracted. There are ceil(n/2) added positions and
floor(n/2) subtracted positions. Sort the squares from largest
to smallest, add the first group, and subtract the rest. The
largest squares then sit on the positive positions.

UZ:
Kvadrat har bir ishorani yo'qotadi, shuning uchun faqat
kattaliklar muhim. Qayta joylashdan keyin juft indekslar
qo'shiladi, toq indekslar ayiriladi. Qo'shiladigan o'rinlar
ceil(n/2) ta, ayiriladiganlari floor(n/2) ta. Kvadratlarni
kattadan kichikka saralaymiz, birinchi guruhni qo'shamiz va
qolganini ayiramiz. Eng katta kvadratlar shunda musbat
o'rinlarda turadi.
"""

from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        sq = sorted((x * x for x in nums), reverse=True)
        plus = (len(nums) + 1) // 2
        return sum(sq[:plus]) - sum(sq[plus:])
