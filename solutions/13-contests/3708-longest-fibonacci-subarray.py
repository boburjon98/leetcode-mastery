"""
3708. Longest Fibonacci Subarray
https://leetcode.com/problems/longest-fibonacci-subarray/

Pattern: Extend a run while each term is the sum of the previous two
Time: O(n)  Space: O(1)
Return the longest contiguous Fibonacci subarray. Length 1 or 2
always counts. n ≤ 1e5.

EN:
Every subarray of length 2 is Fibonacci, so the answer is at
least 2. Scan from the third element. While the current value
equals the sum of the two values before it, the current run
grows by one. Otherwise the run restarts at length 2. Keep the
longest run seen.

UZ:
Uzunligi 2 bo'lgan har bir qism massiv Fibonachchi, shuning uchun
javob kamida 2. Uchinchi elementdan boshlab yuramiz. Joriy qiymat
oldingi ikki qiymat yig'indisiga teng ekan, joriy qator birga
uzayadi. Aks holda qator uzunligi 2 dan qayta boshlanadi. Ko'rilgan
eng uzun qatorni saqlaymiz.
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        best = 2
        cur = 2
        for i in range(2, n):
            if nums[i] == nums[i - 1] + nums[i - 2]:
                cur += 1
            else:
                cur = 2
            best = max(best, cur)
        return best
