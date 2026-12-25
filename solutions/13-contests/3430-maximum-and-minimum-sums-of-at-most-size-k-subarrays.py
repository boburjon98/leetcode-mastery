"""
3430. Maximum and Minimum Sums of at Most Size K Subarrays
https://leetcode.com/problems/maximum-and-minimum-sums-of-at-most-size-k-subarrays/

Pattern: Monotonic stacks plus window counting
Time: O(n)  Space: O(n)
Sum the maximum and the minimum of every subarray whose
length is at most k. n ≤ 8e4, so enumerating subarrays is
too slow.

EN:
For each index, find the previous and next stricter bounds
that stop it from being the maximum or the minimum of a
range. Ties are broken so each equal value owns a distinct
set of subarrays. Inside that range, count how many windows
of length at most k include the index, and add the index
value once per such window. Doing this once for maxima and
once for minima gives the required sum.

UZ:
Har bir indeks uchun uning oraliq maksimumi yoki minimumi
bo'lishini to'xtatadigan oldingi va keyingi qat'iyroq
chegaralarni topamiz. Teng qiymatlar shunday ajratiladiki,
har bir teng qiymat alohida qism massivlar to'plamiga ega
bo'ladi. Shu oraliq ichida uzunligi k dan oshmaydigan va
shu indeksni o'z ichiga olgan oynalar sonini hisoblaymiz
va indeks qiymatini har bir shunday oyna uchun bir marta
qo'shamiz. Buni maksimumlar va minimumlar uchun bir
martadan bajarish kerakli yig'indini beradi.
"""

from typing import List


class Solution:
    def minMaxSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        def contribution(prev, nxt):
            total = 0
            for i in range(n):
                left_limit = prev[i] + 1
                right_limit = min(nxt[i] - 1, i + k - 1)
                if right_limit < i:
                    continue
                left_choices = i - left_limit + 1
                const_end = min(right_limit, left_limit + k - 1)
                if const_end >= i:
                    total += (const_end - i + 1) * left_choices * nums[i]
                start = max(i, const_end + 1)
                if start <= right_limit:
                    cnt = right_limit - start + 1
                    # sum of (i - R + k) for R in [start, right_limit]
                    total += (cnt * (i + k) - (start + right_limit) * cnt // 2) * nums[i]
            return total

        prev_gt = [-1] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()
            prev_gt[i] = stack[-1] if stack else -1
            stack.append(i)

        next_ge = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] < nums[i]:
                stack.pop()
            next_ge[i] = stack[-1] if stack else n
            stack.append(i)

        prev_lt = [-1] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] >= nums[i]:
                stack.pop()
            prev_lt[i] = stack[-1] if stack else -1
            stack.append(i)

        next_le = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            next_le[i] = stack[-1] if stack else n
            stack.append(i)

        return contribution(prev_gt, next_ge) + contribution(prev_lt, next_le)
