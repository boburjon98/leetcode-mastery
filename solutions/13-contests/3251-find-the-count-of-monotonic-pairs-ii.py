"""
3251. Find the Count of Monotonic Pairs II
https://leetcode.com/problems/find-the-count-of-monotonic-pairs-ii/

Pattern: Prefix-sum DP over the non-decreasing half
Time: O(n m)  Space: O(m)
Count pairs of arrays that sum to nums, with the first array
non-decreasing and the second non-increasing. n ≤ 2000,
nums[i] ≤ 1000. Return the count modulo 1e9+7.

EN:
Once arr1[i] is chosen, arr2[i] is fixed as nums[i] minus that
choice. For the next position, the previous first value must
not exceed the new one, and the previous second value must
not be smaller than the new one. Those two bounds collapse to
one upper limit on the previous first value. A prefix sum of
the previous DP row counts every legal previous choice in
constant time.

UZ:
arr1[i] tanlangach, arr2[i] nums[i] dan shu tanlovni ayirish
bilan belgilanadi. Keyingi o'rinda oldingi birinchi qiymat
yangisidan oshmasligi, oldingi ikkinchi qiymat esa yangisidan
kichik bo'lmasligi kerak. Shu ikki chegara oldingi birinchi
qiymat uchun bitta yuqori chegaraga yig'iladi. Oldingi DP
qatorining prefiks yig'indisi har bir qonuniy oldingi tanlovni
doimiy vaqtda sanaydi.
"""


from typing import List


class Solution:
    def countOfPairs(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        dp = [1] * (nums[0] + 1)
        for i in range(1, len(nums)):
            pref = [0]
            for v in dp:
                pref.append((pref[-1] + v) % mod)
            ndp = [0] * (nums[i] + 1)
            for j in range(nums[i] + 1):
                lim = min(j, j + nums[i - 1] - nums[i])
                if lim >= 0:
                    lim = min(lim, len(dp) - 1)
                    ndp[j] = pref[lim + 1]
            dp = ndp
        return sum(dp) % mod
