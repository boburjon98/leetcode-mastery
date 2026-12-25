"""
3810. Minimum Operations to Reach Target Array
https://leetcode.com/problems/minimum-operations-to-reach-target-array/

Pattern: One operation per distinct mismatched source value
Time: O(n)  Space: O(n)
One operation rewrites every maximal segment of a chosen value to
the target values on those indices. n ≤ 1e5.

EN:
Choosing a value rewrites every position that currently holds that
value, and after the rewrite those positions already match the
target. A value that already equals the target everywhere never
needs its own operation. Every distinct value that still differs
from the target in at least one place needs exactly one operation,
so the answer is the number of such values.

UZ:
Qiymatni tanlash shu qiymat turgan har bir pozitsiyani qayta
yozadi va qayta yozilgandan keyin o'sha pozitsiyalar allaqachon
nishonga mos keladi. Hamma joyda nishonga teng qiymat o'z
operatsiyasini talab qilmaydi. Kamida bitta joyda nishondan
farq qiladigan har bir turli qiymat aynan bitta operatsiya
talab qiladi, shuning uchun javob shunday qiymatlar sonidir.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int], target: List[int]) -> int:
        need = set()
        for a, b in zip(nums, target):
            if a != b:
                need.add(a)
        return len(need)
