"""
3914. Minimum Operations to Make Array Non Decreasing
https://leetcode.com/problems/minimum-operations-to-make-array-non-decreasing/

Pattern: Sum positive adjacent drops
Time: O(n)  Space: O(1)
One operation adds any positive x to a subarray. Minimize the sum of
those x values so the array becomes non-decreasing. n ≤ 1e5.

EN:
Raising a prefix only makes later comparisons harder, so every useful
operation can be treated as a suffix raise. Whenever nums[i] is larger
than nums[i + 1], the suffix starting at i + 1 must be lifted by at
least that drop. Lifting the whole suffix by the drop fixes this descent
and increases every later value by the same amount, so the next original
drop stays the same size. The minimum total added is therefore the sum
of nums[i] - nums[i + 1] over every index where the array currently
decreases. An already non-decreasing array costs 0.

UZ:
Prefiksni oshirish keyingi taqqoslashlarni faqat qiyinlashtiradi, shuning
uchun foydali amalni suffiks oshirish deb qarash mumkin. nums[i]
nums[i + 1] dan katta bo'lsa, i + 1 dan boshlanadigan suffiks kamida shu
pasayishga ko'tarilishi kerak. Butun suffiksni shu miqdorga ko'tarish
shu pasayishni tuzatadi va keyingi barcha qiymatlarni bir xil oshiradi,
shuning uchun keyingi asl pasayish o'lchami saqlanadi. Minimal yig'indi
massiv pasayadigan joylardagi nums[i] - nums[i + 1] yig'indisidir.
Allaqachon kamaymaydigan massiv 0 turadi.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                ans += nums[i] - nums[i + 1]
        return ans
