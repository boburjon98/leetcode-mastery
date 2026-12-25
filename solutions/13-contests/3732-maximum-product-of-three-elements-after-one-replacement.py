"""
3732. Maximum Product of Three Elements After One Replacement
https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

Pattern: Replace one value by an endpoint, then take three
Time: O(n log n)  Space: O(n)
Replace exactly one element with a value in [-1e5, 1e5],
then return the maximum product of any three elements.
n ≤ 1e5, and every value already lies in that range.

EN:
The product of three chosen elements is linear in a
replaced value, so an optimal replacement is always
-100000 or 100000. The largest magnitude comes from
keeping the two original values with the largest absolute
values and replacing some other element, which is always
possible because the array has at least three elements.
Choosing the replacement sign makes that product
non-negative, so the candidate is the absolute product of
those two values times 100000. When at least four elements
exist, the chosen triple may also avoid the replaced
element. The best untouched triple is either the three
largest values or the two smallest values times the
largest value. The answer is the maximum of these
candidates.

UZ:
Tanlangan uchta element ko'paytmasi almashtirilgan
qiymatga nisbatan chiziqli, shuning uchun optimal
almashtirish doimo -100000 yoki 100000. Eng katta
modul ikkita eng katta absolut qiymatli asl elementni
saqlab, boshqa bir elementni almashtirishdan chiqadi;
massivda kamida uchta element bo'lgani uchun bu doimo
mumkin. Almashtirish ishorasini tanlash bu ko'paytmani
manfiy emas qiladi, shuning uchun nomzod shu ikki
qiymatning absolut ko'paytmasini 100000 ga ko'paytirishdir.
Kamida to'rtta element bo'lsa, tanlangan uchlik
almashtirilgan elementni chetlab o'tishi ham mumkin.
Tegilmagan eng yaxshi uchlik yo uchta eng katta qiymat,
yo ikkita eng kichik qiymatning eng kattasiga
ko'paytmasi. Javob shu nomzodlarning maksimumidir.
"""

from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        abs_sorted = sorted(nums, key=lambda x: abs(x), reverse=True)
        best = abs(abs_sorted[0] * abs_sorted[1]) * 100000
        if n >= 4:
            vals = sorted(nums)
            best = max(best, vals[-1] * vals[-2] * vals[-3], vals[0] * vals[1] * vals[-1])
        return best
