"""
3505. Minimum Operations to Make Elements Within K Subarrays Equal
https://leetcode.com/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/

Pattern: Sliding median costs plus non-overlapping window DP
Time: O(n log n + nk)  Space: O(nk)
Change values by 1 so at least k non-overlapping subarrays of
length x become constant. n ≤ 1e5, k ≤ 15, |nums[i]| ≤ 1e6.

EN:
The cheapest way to make one window constant is to move every
value to the window median. Keep a sliding window of length x
with two heaps, a max heap for the lower half and a min heap
for the upper half, and delete old values lazily. The median
cost of each window is then the distance from every window
value to that median. After those costs are known, scan the
array and decide for each prefix how many windows to place.
A window that ends at the current index uses the previous
prefix ending just before that window.

UZ:
Bitta oynani o'zgarmas qilishning eng arzon yo'li har bir
qiymatni oyna medianasiga ko'chirish. Uzunligi x bo'lgan
siljuvchi oynani ikki uyum bilan saqlaymiz: pastki yarmi uchun
max uyum va yuqori yarmi uchun min uyum, eski qiymatlarni esa
dangasa o'chiramiz. Har bir oynaning mediana narxi keyin oyna
qiymatlarining shu medianagacha masofasi. Bu narxlar ma'lum
bo'lgach, massivni yurib, har bir prefiksga nechta oyna
joylashni tanlaymiz. Joriy indeksda tugaydigan oyna shu
oynadan oldin tugaydigan oldingi prefiksdan foydalanadi.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        import heapq

        n = len(nums)
        low = []
        high = []
        dead_low = {}
        dead_high = {}
        low_sum = high_sum = 0
        low_size = high_size = 0

        def prune_low():
            while low and dead_low.get(-low[0], 0):
                val = -low[0]
                dead_low[val] -= 1
                if dead_low[val] == 0:
                    del dead_low[val]
                heapq.heappop(low)

        def prune_high():
            while high and dead_high.get(high[0], 0):
                val = high[0]
                dead_high[val] -= 1
                if dead_high[val] == 0:
                    del dead_high[val]
                heapq.heappop(high)

        def rebalance():
            nonlocal low_sum, high_sum, low_size, high_size
            while low_size > high_size + 1:
                prune_low()
                val = -heapq.heappop(low)
                low_sum -= val
                low_size -= 1
                heapq.heappush(high, val)
                high_sum += val
                high_size += 1
            while high_size > low_size:
                prune_high()
                val = heapq.heappop(high)
                high_sum -= val
                high_size -= 1
                heapq.heappush(low, -val)
                low_sum += val
                low_size += 1

        def add(val):
            nonlocal low_sum, high_sum, low_size, high_size
            prune_low()
            if not low or val <= -low[0]:
                heapq.heappush(low, -val)
                low_sum += val
                low_size += 1
            else:
                heapq.heappush(high, val)
                high_sum += val
                high_size += 1
            rebalance()

        def remove(val):
            nonlocal low_sum, high_sum, low_size, high_size
            prune_low()
            if low and val <= -low[0]:
                dead_low[val] = dead_low.get(val, 0) + 1
                low_sum -= val
                low_size -= 1
            else:
                dead_high[val] = dead_high.get(val, 0) + 1
                high_sum -= val
                high_size -= 1
            rebalance()

        def median_cost():
            prune_low()
            med = -low[0]
            return med * low_size - low_sum + high_sum - med * high_size

        m = n - x + 1
        cost = [0] * m
        for i in range(n):
            add(nums[i])
            if i >= x:
                remove(nums[i - x])
            if i >= x - 1:
                cost[i - x + 1] = median_cost()

        inf = 10**18
        dp = [[inf] * (n + 1) for _ in range(k + 1)]
        for i in range(n + 1):
            dp[0][i] = 0
        for t in range(1, k + 1):
            for i in range(1, n + 1):
                dp[t][i] = dp[t][i - 1]
                if i >= x:
                    dp[t][i] = min(dp[t][i], dp[t - 1][i - x] + cost[i - x])
        return dp[k][n]
