"""
3574. Maximize Subarray GCD Score
https://leetcode.com/problems/maximize-subarray-gcd-score/

Pattern: Subarray GCD with one extra factor of two
Time: O(n^2 log A)  Space: O(n)
Each value may be doubled at most once, and at most k values may be
doubled. The score of a subarray is its length times its GCD. Return
the maximum score. n ≤ 1500.

EN:
Doubling a value can raise a subarray GCD only by adding one factor
of two, and only when every element that currently has the fewest
factors of two is doubled. Count the factors of two in each value.
For every subarray, keep the running GCD, the smallest two-count,
and how many elements share that smallest count. If that count is at
most k, the GCD can be doubled. The best length times GCD is the
answer.

UZ:
Qiymatni ikkilantirish qism massiv EKUB ini faqat bitta ikki
ko'paytuvchisi bilan oshirishi mumkin, va faqat hozir eng kam ikki
ko'paytuvchisiga ega har bir element ikkilantirilsa. Har bir
qiymatdagi ikki ko'paytuvchilari sonini sanaymiz. Har bir qism
massiv uchun joriy EKUB, eng kichik ikki soni va shu eng kichik
songa ega elementlar sonini saqlaymiz. Bu son k dan oshmasa, EKUB
ikkilanishi mumkin. Eng yaxshi uzunlik va EKUB ko'paytmasi
javobdir.
"""

from typing import List


class Solution:
    def maxGCDScore(self, nums: List[int], k: int) -> int:
        import math

        n = len(nums)
        v2 = []
        for x in nums:
            c = 0
            while x % 2 == 0:
                x //= 2
                c += 1
            v2.append(c)

        ans = 0
        for left in range(n):
            g = 0
            mn = 10**9
            cnt = 0
            for right in range(left, n):
                g = math.gcd(g, nums[right])
                if v2[right] < mn:
                    mn = v2[right]
                    cnt = 1
                elif v2[right] == mn:
                    cnt += 1
                length = right - left + 1
                score = length * g * (2 if cnt <= k else 1)
                if score > ans:
                    ans = score
        return ans
