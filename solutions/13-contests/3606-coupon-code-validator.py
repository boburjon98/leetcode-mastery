"""
3606. Coupon Code Validator
https://leetcode.com/problems/coupon-code-validator/

Pattern: Filter valid coupons, then sort by category and code
Time: O(n log n)  Space: O(n)
A coupon is valid when it is active, its business line is one of
four categories, and its code is non-empty and uses only letters,
digits, and underscores. n ≤ 100.

EN:
Walk the coupons and keep a code only when it is active, the
business line is electronics, grocery, pharmacy, or restaurant,
and every character of the non-empty code is alphanumeric or an
underscore. Sort the kept coupons by that category order, and by
code inside one category. Return the codes in that order.

UZ:
Kuponlarni ko'rib chiqamiz va kodni faqat u faol bo'lsa, biznes
yo'nalishi electronics, grocery, pharmacy yoki restaurant bo'lsa
va bo'sh bo'lmagan kodning har bir belgisi harf, raqam yoki
pastki chiziq bo'lsa saqlaymiz. Saqlangan kuponlarni shu
toifa tartibida, bitta toifa ichida esa kod bo'yicha saralaymiz.
Kodlarni shu tartibda qaytaramiz.
"""

from typing import List


class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        order = {"electronics": 0, "grocery": 1, "pharmacy": 2, "restaurant": 3}
        valid = []
        for c, b, active in zip(code, businessLine, isActive):
            if not active or b not in order or not c:
                continue
            if all(ch.isalnum() or ch == "_" for ch in c):
                valid.append((order[b], c))
        valid.sort()
        return [c for _, c in valid]
