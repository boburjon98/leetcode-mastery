"""
3843. First Element with Unique Frequency
https://leetcode.com/problems/first-element-with-unique-frequency/

Pattern: Count values, then count how often each frequency appears
Time: O(n)  Space: O(n)
Return the first array value whose frequency is not shared by
any other distinct value. Return -1 if none exists. n ≤ 1e5.

EN:
Count how many times each value appears, then count how many
distinct values share each frequency. Scan the array from left
to right and return the first value whose frequency belongs to
exactly one distinct value. If the scan finishes, return -1.

UZ:
Har bir qiymat necha marta uchrashini sanaymiz, so'ng har bir
chastotani nechta turli qiymat bo'lishishini sanaymiz. Massivni
chapdan o'ngga ko'rib, chastotasi faqat bitta turli qiymatga
tegishli birinchi qiymatni qaytaramiz. Ko'rib chiqish tugasa,
-1 qaytaramiz.
"""

from typing import List


class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        from collections import Counter
        freq = Counter(nums)
        freq_count = Counter(freq.values())
        for x in nums:
            if freq_count[freq[x]] == 1:
                return x
        return -1
