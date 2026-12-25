"""
3684. Maximize Sum of At Most K Distinct Elements
https://leetcode.com/problems/maximize-sum-of-at-most-k-distinct-elements/

Pattern: Deduplicate, sort descending, take at most k
Time: O(n log n)  Space: O(n)
Choose at most k distinct values whose sum is maximum and return
them in strictly descending order. n ≤ 100, nums[i] ≤ 1e9.

EN:
Only distinct values can be chosen, so drop duplicates first.
The largest remaining values give the maximum sum. Sort those
values from large to small and return the first k of them, or
all of them when fewer than k distinct values exist.

UZ:
Faqat turli qiymatlarni tanlash mumkin, shuning uchun avval
takrorlarni olib tashlaymiz. Qolgan eng katta qiymatlar eng
katta yig'indini beradi. Shu qiymatlarni kattadan kichikka
saralab, birinchi k tasini, yoki turli qiymatlar k tadan kam
bo'lsa, hammasini qaytaramiz.
"""

from typing import List


class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        vals = sorted(set(nums), reverse=True)
        return vals[:k]
