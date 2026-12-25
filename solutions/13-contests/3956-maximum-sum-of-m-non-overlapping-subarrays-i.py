"""
3956. Maximum Sum of M Non-Overlapping Subarrays I
https://leetcode.com/problems/maximum-sum-of-m-non-overlapping-subarrays-i/

Pattern: Layered DP + mono deque over prefix sums
Time: O(n * m)  Space: O(n)
n ≤ 1000

EN:
Pick 1..m non-overlapping subarrays, each length in [l, r], maximize total
sum. dp_c[i] = best sum using exactly c subarrays on the first i elements.
Transition: skip, or end a new length-k∈[l,r] subarray at i:
  pref[i] + max_j (dp_{c-1}[j] - pref[j]) for j ∈ [i-r, i-l].
Maintain that max with a mono deque of candidates as i grows. Track the best
dp_c[n] over c = 1..m (at most m).

UZ:
1..m ta kesishmaydigan subarray (har biri uzunligi [l,r]) — yig'indi max.
dp_c[i] — dastlabki i elementda aynan c ta subarray bilan eng yaxshi.
O'tish: o'tkazib yuborish, yoki i da tugaydigan yangi k∈[l,r] subarray:
  pref[i] + max_j (dp_{c-1}[j] - pref[j]), j ∈ [i-r, i-l].
Shu max ni mono deque bilan saqlaymiz. c=1..m bo'yicha dp_c[n] ning eng
yaxshisi (ko'pi bilan m).
"""

from collections import deque
from typing import List


class Solution:
    def maximumSum(self, nums: List[int], m: int, l: int, r: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        neg = -(10**18)
        dp = [0] * (n + 1)
        ans = neg

        for _ in range(m):
            ndp = [neg] * (n + 1)
            dq: deque[int] = deque()
            for i in range(1, n + 1):
                ndp[i] = ndp[i - 1]
                j = i - l
                if j >= 0 and dp[j] != neg:
                    while dq and dp[dq[-1]] - pref[dq[-1]] <= dp[j] - pref[j]:
                        dq.pop()
                    dq.append(j)
                while dq and dq[0] < i - r:
                    dq.popleft()
                if dq:
                    ndp[i] = max(ndp[i], pref[i] + dp[dq[0]] - pref[dq[0]])
            dp = ndp
            ans = max(ans, dp[n])
        return ans
