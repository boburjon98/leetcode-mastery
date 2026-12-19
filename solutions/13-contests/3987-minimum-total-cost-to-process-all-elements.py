"""
3987. Minimum Total Cost to Process All Elements
https://leetcode.com/problems/minimum-total-cost-to-process-all-elements/

Pattern: Greedy top-ups + triangular cost
Time: O(n)  Space: O(1)
Cost of ops is 1+2+…+ops; only the count matters.

EN:
    Start with R=k resources. Scan left→right: if R < nums[i], buy
    ceil((nums[i]−R)/k) more packs of +k (each pack is one op in global
    order). Subtract nums[i] from R. Total cost is ops·(ops+1)/2 mod 1e9+7.

UZ:
R=k resurs bilan boshlaymiz. Chap→o'ng: R < nums[i] bo'lsa ceil((nums[i]−R)/k)
ta +k paket sotib olamiz (har paket global ops tartibida). R dan nums[i] ni
ayiramiz. Jami narx = ops·(ops+1)/2 mod 1e9+7.
"""

from typing import List


class Solution:
    def minimumCost(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        R = k
        ops = 0
        for x in nums:
            if R < x:
                need = x - R
                t = (need + k - 1) // k
                ops += t
                R += t * k
            R -= x
        return ops * (ops + 1) // 2 % MOD
