"""
4014. Minimum Total Price After Applying Discounts
https://leetcode.com/problems/minimum-total-price-after-applying-discounts/

Pattern: Pair the largest prices with the largest discounts
Time: O(n log n + m log m)  Space: O(n + m)
Apply each discount to at most one item and each item to at
most one discount so the total final price is minimized.
prices and discounts lengths ≤ 1e5.

EN:
A discount of d percent on price p saves p*d/100. To
maximize the total saving, sort prices descending and
discounts descending, then give the largest remaining
discount to the largest remaining price. Start from the
sum of all prices and subtract each paired saving. Items
or discounts left unpaired stay unused.

UZ:
p narxga d foiz chegirma p*d/100 tejaydi. Umumiy tejashni
oshirish uchun narxlarni va chegirmalarni kamayish
tartibida saralaymiz, so'ng eng katta qolgan chegirmani
eng katta qolgan narxga beramiz. Barcha narxlar
yig'indisidan boshlaymiz va har bir juftlangan tejashni
ayiramiz. Juftlanmagan mahsulot yoki chegirma
ishlatilmay qoladi.
"""


class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices = sorted(prices, reverse=True)
        discounts = sorted(discounts, reverse=True)
        total = float(sum(prices))
        for p, d in zip(prices, discounts):
            total -= p * d / 100
        return total
