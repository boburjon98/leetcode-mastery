"""
4111. Count Consistent Subarrays I
https://leetcode.com/problems/count-consistent-subarrays-i/

Pattern: Enumerate subarrays with running AND and minimum
Time: O(n^2)  Space: O(1)
A subarray is consistent when the bitwise AND of its elements equals
its minimum. n ≤ 100, so checking every subarray is enough.

EN:
Fix the left end and extend the right end. Keep the running AND and
the running minimum of the current subarray. Both start from the left
element, then each new element updates the AND and may lower the
minimum. The subarray is consistent exactly when those two values are
equal, and the answer counts every such pair of ends.

UZ:
Chap chekkani mahkamlab, o'ng chekkani kengaytiramiz. Joriy qism
massivning yuguruvchi AND ini va yuguruvchi minimumini saqlaymiz.
Ikkalasi ham chap elementdan boshlanadi, keyin har bir yangi element
AND ni yangilaydi va minimumni pasaytirishi mumkin. Qism massiv
aynan shu ikki qiymat teng bo'lganda izchil, javob esa shunday
chekka juftliklarining barchasini sanaydi.
"""


class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            andv = nums[i]
            mn = nums[i]
            for j in range(i, n):
                andv &= nums[j]
                if nums[j] < mn:
                    mn = nums[j]
                if andv == mn:
                    ans += 1
        return ans
