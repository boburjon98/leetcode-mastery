"""
4058. Maximum Pulse Value After One Subarray Rotation
https://leetcode.com/problems/maximum-pulse-value-after-one-subarray-rotation/

Pattern: Alternating prefix + same-parity extrema
Time: O(n)  Space: O(1)

EN:
    Pulse = Σ (-1)^i · nums[i]. A left-rotate of nums[l..r] flips signs on
    that segment in a structured way; the net gain equals twice the drop
    between two alternating prefixes of the same parity. Scan the signed
    prefix, track the best earlier prefix of each parity, and keep the
    minimum (prefix − prior). Answer is original pulse − 2·that minimum
    (covers the no-rotation case when the min is 0).

UZ:
Pulse = Σ (-1)^i · nums[i]. nums[l..r] ni chapga aylantirish shu segmentdagi
ishoralarni o'zgartiradi; foyda bir xil juftlikdagi ikki prefix orasidagi
tushishning ikki barobariga teng. Imzolangan prefixni skanerlashda har bir
parity uchun eng yaxshi oldingi prefixni saqlab, (prefix − prior) minimumini
olamiz. Javob = asl pulse − 2·min (min=0 bo'lsa aylantirmaslik ham qamraladi).
"""

from typing import List


class Solution:
    def maxValue(self, nums: List[int]) -> int:
        prefix = mn = 0
        lookup = [float("-inf"), 0]
        for i, x in enumerate(nums):
            prefix += x * (1 if i % 2 == 0 else -1)
            mn = min(mn, prefix - lookup[i % 2])
            lookup[i % 2] = max(lookup[i % 2], prefix)
        return prefix - 2 * mn
