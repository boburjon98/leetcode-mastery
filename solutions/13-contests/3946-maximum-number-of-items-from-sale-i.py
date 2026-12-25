"""
3946. Maximum Number of Items From Sale I
https://leetcode.com/problems/maximum-number-of-items-from-sale-i/

Pattern: Knapsack with a first-copy bonus
Time: O(n^2 + n * budget)  Space: O(budget)
The first purchased copy of an item grants one free copy of every
other item whose factor is a multiple of that item's factor. Extra
copies of the same item add only themselves. n ≤ 1000 and budget ≤ 1500.

EN:
For each item, count how many other items it unlocks for free. The
first copy of that item is worth one plus that free count; every
later copy is worth one. Run a budget knapsack. For each item, first
record the result of buying its first copy from a state that has not
used the item yet. Then allow further copies, each adding one more
item, from states that already include a purchase of this item. The
answer is the best value over every affordable budget.

UZ:
Har bir buyum uchun u bepul ochadigan boshqa buyumlar sonini
sanaymiz. Shu buyumning birinchi nusxasi bir plyus shu bepul son
qiymatiga ega; keyingi har bir nusxa faqat bir qiymatga ega.
Byudjet bo'yicha ryukzak yuritamiz. Har bir buyum uchun avval uni
hali ishlatmagan holatdan birinchi nusxani sotib olish natijasini
yozamiz. Keyin shu buyum allaqachon sotib olingan holatlardan
qo'shimcha nusxalarga ruxsat beramiz, har biri yana bitta buyum
qo'shadi. Javob har bir yetarli byudjetdagi eng yaxshi qiymatdir.
"""


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        factors = [f for f, _ in items]
        prices = [p for _, p in items]
        gain = [0] * n
        for i in range(n):
            fi = factors[i]
            g = 0
            for j in range(n):
                if i != j and factors[j] % fi == 0:
                    g += 1
            gain[i] = g
        neg = -10**9
        dp = [0] + [neg] * budget
        for i in range(n):
            p = prices[i]
            first = 1 + gain[i]
            ndp = dp[:]
            for b in range(p, budget + 1):
                if dp[b - p] != neg:
                    ndp[b] = max(ndp[b], dp[b - p] + first)
            for b in range(p, budget + 1):
                if ndp[b - p] != neg:
                    ndp[b] = max(ndp[b], ndp[b - p] + 1)
            dp = ndp
        return max(dp)
