"""
3781. Maximum Score After Binary Swaps
https://leetcode.com/problems/maximum-score-after-binary-swaps/

Pattern: Move each 1 left onto the best unused prefix value
Time: O(n log n)  Space: O(n)
Each '1' in s adds nums[i] to the score. A '1' may swap leftward
across a '0'. n ≤ 1e5, nums[i] ≤ 1e9.

EN:
A '1' can only move left, and it cannot pass another '1'. Scan
from left to right and keep every nums value seen so far in a
max heap. When the scan reaches a '1', that '1' may land on any
still unused position in the prefix, so add the largest remaining
heap value to the score and remove it. Positions never chosen by
a '1' stay unused. If s has no '1', the score stays 0.

UZ:
'1' faqat chapga yura oladi va boshqa '1' dan o'ta olmaydi.
Chapdan o'ngga yurib, shu paytgacha ko'rilgan har bir nums
qiymatini max uyumda saqlaymiz. Yurish '1' ga yetganda, bu '1'
prefiksdagi hali ishlatilmagan istalgan pozitsiyaga tushishi
mumkin, shuning uchun uyumdagi eng katta qolgan qiymatni ballga
qo'shamiz va uni olib tashlaymiz. '1' tanlamagan pozitsiyalar
ishlatilmay qoladi. s da '1' bo'lmasa, ball 0 bo'lib qoladi.
"""

import heapq
from typing import List


class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        heap = []
        score = 0
        for i, x in enumerate(nums):
            heapq.heappush(heap, -x)
            if s[i] == "1":
                score += -heapq.heappop(heap)
        return score
