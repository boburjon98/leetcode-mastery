"""
3652. Best Time to Buy and Sell Stock using Strategy
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-using-strategy/

Pattern: Base profit plus one rewritten window
Time: O(n)  Space: O(n)
Profit is the sum of strategy[i] * prices[i]. At most one
change rewrites k consecutive days: the first k/2 become
holds and the last k/2 become sells. k is even, n ≤ 1e5.

EN:
The profit with no change is the sum of strategy times price.
A change of one window removes that window's old profit and
adds the prices of its second half, because those days become
sells and the first half becomes holds. Prefix sums of the
daily profits and of the prices give each window's new profit
in constant time, and the best of those profits and the
unchanged profit is the answer.

UZ:
O'zgarishsiz foyda strategiya va narx ko'paytmalarining
yig'indisidir. Bitta oynani o'zgartirish shu oynaning eski
foydasini olib tashlaydi va ikkinchi yarmining narxlarini
qo'shadi, chunki o'sha kunlar sotuvga, birinchi yarmi esa
ushlab turishga aylanadi. Kunlik foydalar va narxlarning
prefiks yig'indilari har bir oynaning yangi foydasini doimiy
vaqtda beradi, va shu foydalar bilan o'zgarmagan foydaning
eng kattasi javobdir.
"""


from typing import List


class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        base = 0
        for i in range(n):
            base += strategy[i] * prices[i]
        profit = [0] * (n + 1)
        price = [0] * (n + 1)
        for i in range(n):
            profit[i + 1] = profit[i] + strategy[i] * prices[i]
            price[i + 1] = price[i] + prices[i]
        ans = base
        half = k // 2
        for end in range(k, n + 1):
            changed = base - (profit[end] - profit[end - k]) + (price[end] - price[end - half])
            ans = max(ans, changed)
        return ans
