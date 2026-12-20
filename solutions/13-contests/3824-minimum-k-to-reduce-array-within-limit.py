"""
3824. Minimum K to Reduce Array Within Limit
https://leetcode.com/problems/minimum-k-to-reduce-array-within-limit/

Pattern: Binary search the step size
Time: O(n log M)  Space: O(1)
Each operation subtracts k from one element. Return the smallest k
such that the operations needed to make every value non-positive
are at most k^2. n ≤ 1e5, nums[i] ≤ 1e5.

EN:
For a fixed k, each value x needs ceil(x / k) operations, and the
total is the sum of those counts. That total only falls as k grows,
while the limit k^2 rises, so the feasible k values form a suffix.
Binary search the smallest k whose operation count is at most k^2.
The search upper bound is the larger of the maximum value and a
little above the square root of n.

UZ:
Berilgan k uchun har bir x qiymati ceil(x / k) ta amal talab qiladi
va jami shu sonlar yig'indisidir. k o'sganda bu yig'indi kamayadi,
k^2 chegarasi esa o'sadi, shuning uchun yaroqli k lar suffiks hosil
qiladi. Amallar soni k^2 dan oshmaydigan eng kichik k ni binary
search bilan topamiz. Qidiruvning yuqori chegarasi maksimal qiymat
va n ning kvadrat ildizidan biroz kattaroq sonning kattasidir.
"""

from typing import List


class Solution:
    def minimumK(self, nums: List[int]) -> int:
        n = len(nums)
        mx = max(nums)

        def ops(k: int) -> int:
            s = 0
            for x in nums:
                s += (x + k - 1) // k
            return s

        lo, hi = 1, max(mx, int(n ** 0.5) + 2)
        while lo < hi:
            mid = (lo + hi) // 2
            if ops(mid) <= mid * mid:
                hi = mid
            else:
                lo = mid + 1
        return lo
