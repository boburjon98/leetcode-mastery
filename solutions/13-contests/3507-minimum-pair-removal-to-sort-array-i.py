"""
3507. Minimum Pair Removal to Sort Array I
https://leetcode.com/problems/minimum-pair-removal-to-sort-array-i/

Pattern: Simulate replacing the leftmost minimum-sum adjacent pair
Time: O(n^2)  Space: O(n)
Repeatedly replace the adjacent pair with the smallest sum,
choosing the leftmost on ties, until the array is
non-decreasing. n ≤ 50.

EN:
Copy the array and count operations. While any adjacent pair
is out of order, scan every adjacent pair and keep the one
with the smallest sum, preferring the leftmost on a tie.
Replace that pair with the sum and add one operation. When
every neighbor is non-decreasing, return the operation count.

UZ:
Massivdan nusxa olib, amallar sonini hisoblaymiz. Qo'shni
juftlik tartibsiz ekan, har bir qo'shni juftlikni ko'rib
chiqamiz va yig'indisi eng kichik juftlikni tanlaymiz, teng
bo'lsa chapdagisini olamiz. Shu juftlikni yig'indi bilan
almashtirib, bitta amal qo'shamiz. Har bir qo'shni
kamaymaydigan bo'lganda amallar sonini qaytaramiz.
"""

from typing import List


class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        arr = nums[:]
        ops = 0
        while any(arr[i] > arr[i + 1] for i in range(len(arr) - 1)):
            best_i = 0
            best_sum = arr[0] + arr[1]
            for i in range(1, len(arr) - 1):
                sm = arr[i] + arr[i + 1]
                if sm < best_sum:
                    best_sum = sm
                    best_i = i
            arr[best_i] = best_sum
            del arr[best_i + 1]
            ops += 1
        return ops
