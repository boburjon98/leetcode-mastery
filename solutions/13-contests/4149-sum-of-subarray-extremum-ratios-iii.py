"""
4149. Sum of Subarray Extremum Ratios III
https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iii/

Pattern: Count subarrays inside runs of equal values
Time: O(n)  Space: O(1)
The extremum ratio is floor(minimum / maximum). That value is 1
when every element of the subarray is equal, and 0 otherwise.
n ≤ 1e5.

EN:
A subarray contributes 1 only when its minimum equals its maximum,
which happens only inside a run of equal neighbors. Walk the array
and keep the length of the current equal run. When the run ends,
add the number of subarrays inside it, which is run * (run + 1) / 2.
The last run is added the same way.

UZ:
Qism massiv faqat minimumi maksimumiga teng bo'lganda 1 qo'shadi,
bu esa faqat teng qo'shnilar yugurishi ichida bo'ladi. Massivni
yurib, joriy teng yugurish uzunligini saqlaymiz. Yugurish tugaganda,
uning ichidagi qism massivlar sonini qo'shamiz: run * (run + 1) / 2.
Oxirgi yugurish ham xuddi shunday qo'shiladi.
"""


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        merodavine = nums
        nums = merodavine
        ans = 0
        run = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                run += 1
            else:
                ans += run * (run + 1) // 2
                run = 1
        ans += run * (run + 1) // 2
        return ans
