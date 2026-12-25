"""
3806. Maximum Bitwise AND After Increment Operations
https://leetcode.com/problems/maximum-bitwise-and-after-increment-operations/

Pattern: Greedy high-bit construction with cheapest subset costs
Time: O(B n log n)  Space: O(n)
Spend at most k increments, then choose m values and maximize their
bitwise AND. n ≤ 5e4 and values, k ≤ 1e9, so B is the bit length of
max(nums) + k.

EN:
A larger AND prefers higher bits, so try bits from high to low. For
a candidate target, the cheapest way to make one number contain every
target bit is to raise it just far enough to fill the highest missing
target bit and the lower bits that target still needs. Compute that
increment cost for every number, sort the costs, and keep the target
when the m cheapest numbers fit inside the remaining budget k. Bits
that survive this check stay set in the answer.

UZ:
Kattaroq AND yuqori bitlarni afzal ko'radi, shuning uchun bitlarni
yuqoridan pastga sinaymiz. Nomzod nishon uchun bitta sonni barcha
nishon bitlarini o'z ichiga oladigan qilishning eng arzon yo'li uni
eng yuqori yetishmayotgan nishon bitini va nishon hali talab qiladigan
pastki bitlarni to'ldirishgacha oshirishdir. Shu oshirish narxini har
son uchun hisoblaymiz, narxlarni saralaymiz va eng arzon m ta son
qolgan k byudjetiga sig'sa, nishonni saqlaymiz. Bu tekshiruvdan
o'tgan bitlar javobda o'rnatilgan holda qoladi.
"""


class Solution:
    def maximumAND(self, nums: list[int], k: int, m: int) -> int:
        mx = (max(nums) + k).bit_length()
        ans = 0
        n = len(nums)
        cost = [0] * n
        for bit in range(mx - 1, -1, -1):
            target = ans | (1 << bit)
            for i, x in enumerate(nums):
                j = (target & ~x).bit_length()
                mask = (1 << j) - 1
                cost[i] = (target & mask) - (x & mask)
            cost.sort()
            total = 0
            for i in range(m):
                total += cost[i]
                if total > k:
                    break
            if total <= k:
                ans = target
        return ans
