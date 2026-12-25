"""
3321. Find X-Sum of All K-Long Subarrays II
https://leetcode.com/problems/find-x-sum-of-all-k-long-subarrays-ii/

Pattern: Sliding frequencies with an ordered top-x set
Time: O(n log n)  Space: O(n)
The x-sum keeps the x most frequent values, breaking ties by
the larger value, and sums those kept occurrences. n ≤ 1e5.

EN:
Slide a window of length k and keep the frequency of each value.
Store every present value as the pair (frequency, value) in an
ordered set, so a larger frequency ranks higher and a tie goes
to the larger value. Keep a second ordered set with the best
min(x, distinct) pairs and maintain the sum of frequency times
value over that set. When a frequency changes, remove the old
pair, insert the new one, and restore the top set by moving at
most one boundary pair. Each window answer is that maintained
sum.

UZ:
Uzunligi k bo'lgan oynani siljitamiz va har bir qiymat
chastotasini saqlaymiz. Mavjud har bir qiymatni (chastota,
qiymat) juftligi sifatida tartiblangan to'plamda saqlaymiz,
shunda kattaroq chastota yuqoriroq turadi va tenglikda kattaroq
qiymat yutadi. Eng yaxshi min(x, turli qiymat) juftlikni ikkinchi
tartiblangan to'plamda saqlaymiz va shu to'plamdagi chastota
bilan qiymat ko'paytmasi yig'indisini yuritamiz. Chastota
o'zgaganda eski juftlikni olib, yangisini qo'yamiz va ko'pi bilan
bitta chegara juftligini ko'chirib yuqori to'plamni tiklaymiz.
Har bir oyna javobi shu yuritilgan yig'indi.
"""

from typing import List
from collections import Counter
from sortedcontainers import SortedList


class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        freq = Counter()
        big = SortedList()
        small = SortedList()
        top_sum = 0

        def pair(val):
            return (freq[val], val)

        def add_top(p):
            nonlocal top_sum
            big.add(p)
            top_sum += p[0] * p[1]

        def drop_top(p):
            nonlocal top_sum
            big.remove(p)
            top_sum -= p[0] * p[1]

        def rebalance():
            while len(big) > x:
                worst = big[0]
                drop_top(worst)
                small.add(worst)
            while len(big) < x and small:
                best = small[-1]
                small.remove(best)
                add_top(best)
            while big and small and big[0] < small[-1]:
                worst = big[0]
                best = small[-1]
                drop_top(worst)
                small.remove(best)
                small.add(worst)
                add_top(best)

        def change(val, delta):
            old = freq[val]
            if old:
                p = (old, val)
                if p in big:
                    drop_top(p)
                else:
                    small.remove(p)
            neu = old + delta
            if neu:
                freq[val] = neu
                small.add((neu, val))
            elif val in freq:
                del freq[val]
            rebalance()

        ans = []
        for i, val in enumerate(nums):
            change(val, 1)
            if i >= k:
                change(nums[i - k], -1)
            if i >= k - 1:
                ans.append(top_sum)
        return ans
