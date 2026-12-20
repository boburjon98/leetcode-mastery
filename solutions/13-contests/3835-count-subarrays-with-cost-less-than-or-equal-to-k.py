"""
3835. Count Subarrays With Cost Less Than or Equal to K
https://leetcode.com/problems/count-subarrays-with-cost-less-than-or-equal-to-k/

Pattern: Sliding window with monotonic max and min deques
Time: O(n)  Space: O(n)
A subarray costs (max - min) times its length. Count the subarrays
whose cost is at most k. n ≤ 1e5 and k ≤ 1e15.

EN:
Extend the right end and keep the current window maximum and minimum
in two deques. While the window cost exceeds k, drop indices that
leave the left end and advance the left end. Every start between the
left end and the right end then forms a valid subarray ending at the
right end, so that count is added to the answer.

UZ:
O'ng chetni kengaytirib, joriy oyna maksimumi va minimumini ikki
deque da saqlaymiz. Oyna narxi k dan oshsa, chap chetdan chiqqan
indekslarni tashlab, chap chetni siljitamiz. Chap chet va o'ng chet
orasidagi har bir boshlanish o'ng chetda tugaydigan yaroqli
qism massiv beradi, shuning uchun shu son javobga qo'shiladi.
"""

from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        from collections import deque

        n = len(nums)
        maxd = deque()
        mind = deque()
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            while maxd and nums[maxd[-1]] <= x:
                maxd.pop()
            maxd.append(right)
            while mind and nums[mind[-1]] >= x:
                mind.pop()
            mind.append(right)
            while left <= right and (nums[maxd[0]] - nums[mind[0]]) * (right - left + 1) > k:
                if maxd[0] == left:
                    maxd.popleft()
                if mind[0] == left:
                    mind.popleft()
                left += 1
            ans += right - left + 1
        return ans
