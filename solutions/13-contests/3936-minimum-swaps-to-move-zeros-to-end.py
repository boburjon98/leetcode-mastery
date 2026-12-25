"""
3936. Minimum Swaps to Move Zeros to End
https://leetcode.com/problems/minimum-swaps-to-move-zeros-to-end/

Pattern: Counting / prefix zeros
Time: O(n)  Space: O(1)
Any two indices may swap; order among zeros/nonzeros does not matter.

EN:
    Let keep = n − (#zeros) be the final nonzero prefix length. Every zero
    already sitting in nums[:keep] must swap with a nonzero in the suffix,
    so the answer is exactly that count.

UZ:
keep = n − (nol soni) — yakuniy nol emas prefiks. nums[:keep] dagi har bir
nol suffiksdagi nol emas bilan almashtiriladi, shuning uchun javob shu son.
"""

from typing import List


class Solution:
    def minimumSwaps(self, nums: List[int]) -> int:
        zeros = sum(1 for x in nums if x == 0)
        keep = len(nums) - zeros
        return sum(1 for x in nums[:keep] if x == 0)
