"""
3731. Find Missing Elements
https://leetcode.com/problems/find-missing-elements/

Pattern: Scan the closed range between the minimum and maximum
Time: O(n)  Space: O(n)
nums has unique integers. The original range still contains
its smallest and largest values. Return the missing integers
in that range, sorted. n ≤ 100, nums[i] ≤ 100.

EN:
The missing values can only lie between the smallest and
largest numbers still present, because those two endpoints
belong to the original range. Put the array in a set and
walk every integer from that minimum through that maximum.
Any integer absent from the set is missing, and scanning in
order returns those integers already sorted.

UZ:
Yo'qolgan qiymatlar faqat hali mavjud eng kichik va eng katta
sonlar orasida bo'lishi mumkin, chunki shu ikki chegara
dastlabki oraliqqa tegishli. Massivni to'plamga joylang va
shu minimumdan shu maksimumgacha har bir butun sonni
yuring. To'plamda yo'q har qanday butun son yo'qolgan, va
tartibda yurish shu sonlarni allaqachon saralangan holda
qaytaradi.
"""


class Solution:
    def findMissingElements(self, nums: list[int]) -> list[int]:
        s = set(nums)
        return [x for x in range(min(nums), max(nums) + 1) if x not in s]
