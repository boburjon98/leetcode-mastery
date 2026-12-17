"""
4013. Count Subarrays With Even Odd Ratio II
https://leetcode.com/problems/count-subarrays-with-even-odd-ratio-ii/

Pattern: Prefix transform + Fenwick (BIT)
Time: O(n log n)  Space: O(n)
Valid ⇔ y>0 and x/y ≤ a/b ⇔ prefix pairs with s[L] ≤ s[R].

EN:
    Map even→+b, odd→−a. Then ay−bx ≥ 0 ⇔ subarray sum ≥ 0, which also
    forces y>0. Compress prefixes; for each R query how many earlier L have
    s[L] ≤ s[R], then insert s[R] into the BIT.

UZ:
Juft→+b, toq→−a. ay−bx ≥ 0 ⇔ qisman yig'indi ≥ 0 (y>0 ham chiqadi).
Prefikslarni siqamiz; har R da s[L]≤s[R] bo'lgan L lar sonini so'raymiz,
keyin s[R] ni BIT ga qo'shamiz.
"""

from typing import List


class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i, x in enumerate(nums):
            prefix[i + 1] = prefix[i] + (b if x % 2 == 0 else -a)

        vals = sorted(set(prefix))
        mp = {v: i for i, v in enumerate(vals)}
        m = len(vals)
        bit = [0] * (m + 1)

        def add(i: int, d: int = 1) -> None:
            i += 1
            while i <= m:
                bit[i] += d
                i += i & -i

        def query(i: int) -> int:
            # sum of ranks [0..i] inclusive; i may be -1
            if i < 0:
                return 0
            i += 1
            s = 0
            while i:
                s += bit[i]
                i -= i & -i
            return s

        ans = 0
        for i, v in enumerate(prefix):
            idx = mp[v]
            ans += i - query(idx - 1)
            add(idx)
        return ans
