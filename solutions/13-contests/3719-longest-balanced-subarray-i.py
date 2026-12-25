"""
3719. Longest Balanced Subarray I
https://leetcode.com/problems/longest-balanced-subarray-i/

Pattern: Enumerate every subarray and count distinct parities
Time: O(n^2)  Space: O(n)
Return the longest subarray in which the number of distinct even
values equals the number of distinct odd values. n ≤ 1500.

EN:
Fix the left end of the subarray and extend the right end one
step at a time. Keep a map of the even values seen so far and a
map of the odd values, and count how many distinct values of
each parity have appeared. Whenever those two counts are equal,
the current subarray is balanced, so update the best length.
Trying every left end covers every subarray.

UZ:
Qism massivning chap chegarasini belgilaymiz va o'ng chegarani
birma-bir uzaytiramiz. Hozirgacha ko'rilgan juft qiymatlar
xaritasi va toq qiymatlar xaritasini yuritamiz hamda har bir
juftlikdagi turli qiymatlar sonini sanaymiz. Bu ikki sanoq teng
bo'lganda joriy qism massiv muvozanatli, shuning uchun eng yaxshi
uzunlikni yangilaymiz. Har bir chap chegarani sinash barcha
qism massivlarni qamrab oladi.
"""


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            even = {}
            odd = {}
            de = do = 0
            for j in range(i, n):
                x = nums[j]
                if x % 2 == 0:
                    if x not in even:
                        even[x] = 1
                        de += 1
                else:
                    if x not in odd:
                        odd[x] = 1
                        do += 1
                if de == do:
                    ans = max(ans, j - i + 1)
        return ans
