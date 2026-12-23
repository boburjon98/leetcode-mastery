"""
3737. Count Subarrays With Majority Element I
https://leetcode.com/problems/count-subarrays-with-majority-element-i/

Pattern: Fix the left end and count the target while extending
Time: O(n^2)  Space: O(1)
Count subarrays in which target appears strictly more than half
the time. n ≤ 1000.

EN:
The length limit allows checking every subarray. Start at each
left index and extend the right index one step at a time. Keep
how many times target has appeared in the current subarray. The
target is a strict majority exactly when twice that count is
greater than the current length. Add one to the answer whenever
that holds.

UZ:
Uzunlik chegarasi har bir qism massivni tekshirishga imkon beradi.
Har bir chap indeksdan boshlaymiz va o'ng indeksni birma-bir
uzaytiramiz. Joriy qism massivda target necha marta uchraganini
saqlaymiz. Target qat'iy ko'pchilik bo'lishi shu sanoqning
ikkilangani joriy uzunlikdan katta bo'lishi bilan bir xil.
Bu shart bajarilganda javobga bir qo'shamiz.
"""

from typing import List


class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            cnt = 0
            for j in range(i, n):
                if nums[j] == target:
                    cnt += 1
                if cnt * 2 > j - i + 1:
                    ans += 1
        return ans
