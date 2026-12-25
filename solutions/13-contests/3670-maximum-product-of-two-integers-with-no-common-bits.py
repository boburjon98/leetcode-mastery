"""
3670. Maximum Product of Two Integers With No Common Bits
https://leetcode.com/problems/maximum-product-of-two-integers-with-no-common-bits/

Pattern: Submask maxima, then pair with the complementary mask
Time: O(n + b 2^b)  Space: O(2^b)
Choose two values whose set bits are disjoint and maximize
their product. Return 0 if no such pair exists.
n ≤ 1e5, nums[i] ≤ 1e6, so b is at most 20.

EN:
Each value is stored on its own bit mask. A pass over every
bit then copies the largest stored value onto every mask that
contains those bits, so best[mask] becomes the largest input
whose bits are a subset of mask. For a value x, the bits x
does not use form the complementary mask, and the largest
value on that mask shares no set bit with x. The largest
product of x with that complementary maximum is the answer.

UZ:
Har bir qiymat o'z bit maskasiga yoziladi. Keyin har bir bit
bo'ylab o'tish eng katta saqlangan qiymatni shu bitlarni
o'z ichiga olgan har bir maskaga ko'chiradi, shunda
best[mask] bitlari maskaning qismi bo'lgan eng katta kirish
qiymatiga aylanadi. x qiymati uchun x ishlatmaydigan bitlar
to'ldiruvchi maskani hosil qiladi, va shu maskadagi eng katta
qiymat x bilan umumiy o'rnatilgan bitga ega emas. x va shu
to'ldiruvchi maksimumning eng katta ko'paytmasi javobdir.
"""


from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        bits = max(nums).bit_length()
        size = 1 << bits
        best = [0] * size
        for x in nums:
            if x > best[x]:
                best[x] = x
        for b in range(bits):
            bit = 1 << b
            for mask in range(size):
                if mask & bit and best[mask ^ bit] > best[mask]:
                    best[mask] = best[mask ^ bit]
        full = size - 1
        ans = 0
        for x in nums:
            ans = max(ans, x * best[full ^ x])
        return ans
