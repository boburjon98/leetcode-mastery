"""
4109. Count Valid Suffix Sorts II
https://leetcode.com/problems/count-valid-suffix-sorts-ii/

Pattern: Sliding-window anagrams + Z-function + last ascent
Time: O(n + m)  Space: O(n + m)

EN:
After sorting suffix nums[i..] descending, the result equals window a =
target[k..k+n) iff: (1) a is a multiset-anagram of nums, (2) a[:i] equals
nums[:i], (3) a[i:] is non-increasing. Find anagram starts with a sliding
window; Z on nums+target gives the longest shared prefix length with nums;
last_inc[j] = latest ascent ≤ j in target. Valid i lie in
[max(last_inc[k+n-1]-k, 0), min(z[n+k], n-1)].

UZ:
nums[i..] ni kamayish tartibida saralashdan so'ng natija a = target[k..k+n)
bo'lishi uchun: (1) a — nums ning multiset-anagrami, (2) a[:i] == nums[:i],
(3) a[i:] kamaymaydigan emas (non-increasing). Anagramlarni oynada topamiz;
nums+target uchun Z — nums bilan umumiy prefiks; last_inc[j] — target dagi
oxirgi o'sish. Yaroqli i:
[max(last_inc[k+n-1]-k, 0), min(z[n+k], n-1)].
"""

from collections import Counter
from typing import List


class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> List[int]:
        n, m = len(nums), len(target)
        valid = self._find_anagrams(target, nums)
        z = self._calc_z(nums + target)

        last_inc = [0] * m
        for i in range(1, m):
            last_inc[i] = i if target[i - 1] < target[i] else last_inc[i - 1]

        ans = [0] * len(valid)
        for k, ok in enumerate(valid):
            if ok:
                lo = max(last_inc[k + n - 1] - k, 0)
                hi = min(z[n + k], n - 1)
                ans[k] = max(hi - lo + 1, 0)
        return ans

    def _find_anagrams(self, s: List[int], p: List[int]) -> List[bool]:
        diff = Counter(p)
        valid = [False] * (len(s) - len(p) + 1)
        left = 0
        for right, x in enumerate(s):
            diff[x] -= 1
            while diff[x] < 0:
                diff[s[left]] += 1
                left += 1
            if right - left + 1 == len(p):
                valid[left] = True
        return valid

    def _calc_z(self, s: List[int]) -> List[int]:
        n = len(s)
        z = [0] * n
        box_l = box_r = 0
        for i in range(1, n):
            if i <= box_r:
                z[i] = min(z[i - box_l], box_r - i + 1)
            while i + z[i] < n and s[z[i]] == s[i + z[i]]:
                box_l, box_r = i, i + z[i]
                z[i] += 1
        return z
