"""
3937. Minimum Operations to Make Array Modulo Alternating I
https://leetcode.com/problems/minimum-operations-to-make-array-modulo-alternating-i/

Pattern: Enumerate even/odd residues
Time: O(n · k²)  Space: O(1)
±1 ops; even indices ≡ x, odd ≡ y (mod k), x ≠ y. Min total.

EN:
    For each distinct pair (x, y), cost of moving val%k to target is the
    circular distance on the k-cycle. Sum over indices (even→x, odd→y);
    take the minimum over pairs.

UZ:
Har x ≠ y juftlik uchun val%k ni target ga aylantirish — k-sikldagi
aylana masofa. Juft indekslar → x, toq → y; juftliklar bo'yicha minimum.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        def cost(val: int, target: int) -> int:
            cur = val % k
            return min((target - cur) % k, (cur - target) % k)

        ans = 10**18
        for x in range(k):
            for y in range(k):
                if x == y:
                    continue
                tot = 0
                for i, v in enumerate(nums):
                    tot += cost(v, x if i % 2 == 0 else y)
                if tot < ans:
                    ans = tot
        return int(ans)
