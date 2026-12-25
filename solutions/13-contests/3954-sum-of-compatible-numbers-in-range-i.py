"""
3954. Sum of Compatible Numbers in Range I
https://leetcode.com/problems/sum-of-compatible-numbers-in-range-i/

Pattern: Enumeration / bitmasks
Time: O(k)  Space: O(1)
Compatible x: |n−x|≤k and (n & x)==0.

EN:
    Scan x from max(1, n−k) to n+k. Add every positive x with no shared
    1-bits against n. Range length is O(k) and k≤100, so a direct loop
    is enough.

UZ:
x ni max(1, n−k) dan n+k gacha ko'rib chiqamiz. n bilan umumiy 1-biti
yo'q musbat x larni yig'amiz. Oraliq O(k), k≤100 — oddiy sikl yetarli.
"""


class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        total = 0
        for x in range(max(1, n - k), n + k + 1):
            if abs(n - x) <= k and (n & x) == 0:
                total += x
        return total
