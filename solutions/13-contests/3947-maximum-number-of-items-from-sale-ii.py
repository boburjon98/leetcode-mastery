"""
3947. Maximum Number of Items From Sale II
https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/

Pattern: Buy double-value copies first, then cheapest leftovers
Time: O(n log n + F log F)  Space: O(n)
Each item type can grant one free copy of another item whose
factor is a multiple, once per purchased copy, up to the number
of such other items. n ≤ 1e5, budget ≤ 1e9.

EN:
For a factor f, count how many items have a factor that is a
multiple of f. One item with that factor can unlock one fewer
than that count. Each of those first copies costs its price and
yields two items: the purchase plus one free copy. Later copies
yield only one. The cheapest price is pmin. Buy the double-value
copies of every cheapest item first. If the budget cannot finish
them, the leftover is smaller than pmin and the answer is done.
Otherwise buy double-value copies of items priced above pmin and
at most 2 * pmin, cheapest first, because a dearer double copy
costs more than two cheapest single copies. Spend whatever budget
remains on cheapest copies, each worth one more item.

UZ:
f omili uchun omili f ning karralisi bo'lgan buyumlar sonini
sanaymiz. Shu omilli bitta buyum bundan bittaga kam buyumni
ochishi mumkin. Shu birinchi nusxalarning har biri o'z narxiga
tushadi va ikkita buyum beradi: xarid plyus bitta bepul nusxa.
Keyingi nusxalar faqat bitta beradi. Eng arzon narx pmin. Avval
har bir eng arzon buyumning ikki qiymatli nusxalarini sotib
olamiz. Byudjet ularni tugata olmasa, qoldiq pmin dan kichik va
javob tayyor. Aks holda narxi pmin dan yuqori va ko'pi bilan
2 * pmin bo'lgan buyumlarning ikki qiymatli nusxalarini eng
arzonidan boshlab olamiz, chunki qimmatroq ikki qiymatli nusxa
ikkita eng arzon yakka nusxadan qimmatroq. Qolgan byudjetni eng
arzon nusxalarga sarflaymiz, har biri yana bitta buyum beradi.
"""

from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for f, _ in items:
            freq[f] += 1
        div_cnt = [0] * (n + 1)
        for f in range(1, n + 1):
            s = 0
            for m in range(f, n + 1, f):
                s += freq[m]
            div_cnt[f] = s

        pmin = min(price for _, price in items)
        ans = 0
        unlocked = True
        for f, price in items:
            if price != pmin:
                continue
            e = div_cnt[f] - 1
            take = min(e, budget // price)
            ans += 2 * take
            budget -= take * price
            if take < e:
                unlocked = False
        if not unlocked:
            return ans

        groups = {}
        for f, price in items:
            if price <= pmin or price > 2 * pmin:
                continue
            e = div_cnt[f] - 1
            if e > 0:
                groups[price] = groups.get(price, 0) + e
        for price in sorted(groups):
            if budget < price:
                break
            take = min(groups[price], budget // price)
            ans += 2 * take
            budget -= take * price
        ans += budget // pmin
        return ans
