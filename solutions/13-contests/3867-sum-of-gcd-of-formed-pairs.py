"""
3867. Sum of GCD of Formed Pairs
https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/

Pattern: Prefix gcd with the running maximum, then pair ends
Time: O(n log n + n log A)  Space: O(n)
prefixGcd[i] = gcd(nums[i], max(nums[0..i])). Sort those values,
pair the smallest remaining with the largest remaining, and sum
the gcd of each pair. An odd leftover is ignored. n ≤ 1e5.

EN:
Walk the array while tracking the maximum seen so far. The
prefix value at each index is the gcd of the current number and
that maximum. Sort the prefix values. Pair index 0 with the last
index, then move both ends inward, adding the gcd of each pair.
Stop when the ends meet or cross, which drops the middle value
when the length is odd.

UZ:
Massivni yurib, shu paytgacha ko'rilgan maksimumni saqlaymiz.
Har bir indeksdagi prefiks qiymat joriy son va shu maksimumning
EKUB i. Prefiks qiymatlarni saralaymiz. 0-indeksni oxirgi indeks
bilan juftlaymiz, keyin ikkala uchni ichkariga siljitib, har bir
juftning EKUB ini qo'shamiz. Uchlar uchrashganda yoki kesishganda
to'xtaymiz, uzunlik toq bo'lsa o'rtadagi qiymat tashlab ketiladi.
"""

import math
from typing import List

class Solution:
    def gcdSum(self, nums: List[int]) -> int:
        prefix = []
        mx = 0
        for x in nums:
            if x > mx:
                mx = x
            prefix.append(math.gcd(x, mx))
        prefix.sort()
        total = 0
        left = 0
        right = len(prefix) - 1
        while left < right:
            total += math.gcd(prefix[left], prefix[right])
            left += 1
            right -= 1
        return total
