"""
3976. Maximum Subarray Sum After Multiplier
https://leetcode.com/problems/maximum-subarray-sum-after-multiplier/

Pattern: Prefix of scaled middle + optional left/right Kadane arms
Time: O(n)  Space: O(n)
Exactly one contiguous multiply-by-k or trunc-divide-by-k; then max subarray.

EN:
    Baseline = plain Kadane. Precompute best subarray ending before L and
    starting after R. For a scaled middle [L..R] with prefix pb of x*k (and
    separately int(x/k)), maximize left_arm − pb[L] + pb[R+1] + right_arm
    via a running best_left as R sweeps.

UZ:
Baseline — oddiy Kadane. L dan oldin tugaydigan va R dan keyin boshlanadigan
eng yaxshi subarray. O'rtasi x*k (va alohida int(x/k)) pb prefiksi bilan:
R siljiganda best_left orqali left − pb[L] + pb[R+1] + right ni maksimallashtiramiz.
"""

from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        def kadane(arr: list[int]) -> int:
            best = cur = arr[0]
            for x in arr[1:]:
                cur = x if cur + x < x else cur + x
                if cur > best:
                    best = cur
            return best

        ans = kadane(nums)
        end = [0] * n
        end[0] = nums[0]
        for i in range(1, n):
            end[i] = (
                nums[i]
                if end[i - 1] + nums[i] < nums[i]
                else end[i - 1] + nums[i]
            )

        start = [0] * n
        start[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            start[i] = (
                nums[i]
                if nums[i] + start[i + 1] < nums[i]
                else nums[i] + start[i + 1]
            )

        def consider(b: list[int]) -> None:
            nonlocal ans
            pb = [0] * (n + 1)
            for i in range(n):
                pb[i + 1] = pb[i] + b[i]
            best_left = -10**30
            for R in range(n):
                leftR = 0 if R == 0 else (0 if end[R - 1] < 0 else end[R - 1])
                cand = leftR - pb[R]
                if cand > best_left:
                    best_left = cand
                right = (
                    0
                    if R == n - 1
                    else (0 if start[R + 1] < 0 else start[R + 1])
                )
                total = best_left + pb[R + 1] + right
                if total > ans:
                    ans = total

        consider([x * k for x in nums])
        consider([int(x / k) for x in nums])
        return ans
