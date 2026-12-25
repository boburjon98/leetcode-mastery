"""
3487. Maximum Unique Subarray Sum After Deletion
https://leetcode.com/problems/maximum-unique-subarray-sum-after-deletion/

Pattern: Sum of distinct positive values
Time: O(n)  Space: O(n)
Delete any elements, then choose a subarray whose values
are unique and whose sum is as large as possible. The
array must stay non-empty. n ≤ 100.

EN:
Any subsequence can be made into one subarray by deleting
the elements between its members, so the unique-subarray
rule is the same as choosing a set of distinct values.
A negative value only lowers the sum, and a repeated
positive value cannot be kept twice. If at least one
positive value exists, keep each distinct positive value
once and delete everything else. If every value is zero
or negative, the best non-empty choice is the largest
value, because that value is the least harmful.

UZ:
A'zolari orasidagi elementlarni o'chirish orqali istalgan
qismketma-ketlikni bitta qismmassivga aylantirish mumkin,
shuning uchun noyob qismmassiv qoidasi turli qiymatlar
to'plamini tanlash bilan bir xil. Manfiy qiymat faqat
yig'indini kamaytiradi, takrorlangan musbat qiymat esa
ikki marta saqlanmaydi. Kamida bitta musbat qiymat bo'lsa,
har bir farqli musbat qiymatni bir marta saqlaymiz va
qolganini o'chiramiz. Barcha qiymatlar nol yoki manfiy
bo'lsa, bo'sh bo'lmagan eng yaxshi tanlov eng katta
qiymatdir, chunki u eng kam zarar keltiradi.
"""

from typing import List


class Solution:
    def maxSum(self, nums: List[int]) -> int:
        positives = {x for x in nums if x > 0}
        if positives:
            return sum(positives)
        return max(nums)
