"""
3689. Maximum Total Subarray Value I
https://leetcode.com/problems/maximum-total-subarray-value-i/

Pattern: Repeat the subarray whose range equals the whole array
Time: O(n)  Space: O(1)
Choose exactly k subarrays, repeats allowed, and maximize the
sum of max minus min. n ≤ 5e4, k ≤ 1e5.

EN:
A subarray value is its maximum minus its minimum. No subarray
can beat the maximum minus the minimum of the whole array. Any
subarray that covers both a global maximum and a global minimum
already reaches that value, and the whole array is one such
subarray. The same subarray may be chosen more than once, so
the best total is that value taken k times.

UZ:
Qismmassiv qiymati uning maksimumidan minimumini ayirish.
Hech bir qismmassiv butun massivning maksimumidan minimumini
ayirishdan oshib keta olmaydi. Global maksimum va global
minimumni qamrab olgan har qanday qismmassiv shu qiymatga
yetadi, butun massiv esa shunday qismmassivlardan biri. Xuddi
shu qismmassivni bir necha marta tanlash mumkin, shuning uchun
eng yaxshi yig'indi shu qiymatni k marta olishdir.
"""

from typing import List


class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        return k * (max(nums) - min(nums))
