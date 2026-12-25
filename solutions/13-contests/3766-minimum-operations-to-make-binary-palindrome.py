"""
3766. Minimum Operations to Make Binary Palindrome
https://leetcode.com/problems/minimum-operations-to-make-binary-palindrome/

Pattern: Precompute binary palindromes, nearest distance
Time: O(P + n P)  Space: O(P)
For each nums[i], return the fewest ±1 moves to a number whose
binary form is a palindrome. n ≤ 5000, nums[i] ≤ 5000.

EN:
Build every binary palindrome whose value is below a safe
upper bound past 5000. For each query value, scan that sorted
list and keep the smallest absolute difference. Once a
candidate is already larger than the query and distances stop
improving, stop early. Append that best distance for every
query.

UZ:
5000 dan xavfsiz yuqori chegaragacha bo'lgan barcha ikkilik
palindromlarni quramiz. Har bir so'rov qiymati uchun shu
saralangan ro'yxatni skan qilib, eng kichik absolyut farqni
saqlaymiz. Nomzod allaqachon so'rovdan katta bo'lib, masofalar
yaxshilanmasa, erta to'xtaymiz. Har bir so'rov uchun shu eng
yaxshi masofani qo'shamiz.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> List[int]:
        pals = []
        for x in range(1, 20000):
            b = bin(x)[2:]
            if b == b[::-1]:
                pals.append(x)
        ans = []
        for v in nums:
            best = abs(v - pals[0])
            for p in pals:
                d = abs(v - p)
                if d < best:
                    best = d
                elif p > v and d >= best:
                    break
            ans.append(best)
        return ans
