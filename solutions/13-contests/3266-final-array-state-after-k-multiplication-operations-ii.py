"""
3266. Final Array State After K Multiplication Operations II
https://leetcode.com/problems/final-array-state-after-k-multiplication-operations-ii/

Pattern: Heap until values catch the original maximum
Time: O(n log n log M + n log k)  Space: O(n)
Each operation multiplies the first minimum by multiplier.
After k operations, reduce every value modulo 1e9+7.
n ≤ 1e4, k ≤ 1e9, multiplier ≤ 1e6.

EN:
If the multiplier is 1, every value stays the same. Otherwise
a min-heap repeats the operation while some value is still
below the original maximum and operations remain. Once every
value has reached that maximum, each later operation turns
the current minimum into a new maximum, so every n operations
multiply every value once. The remaining operations are split
into full rounds and a remainder, and modular exponentiation
applies those multiplications.

UZ:
Ko'paytuvchi 1 bo'lsa, har bir qiymat o'zgarmaydi. Aks holda
min-uyum biror qiymat hali dastlabki maksimumdan past va
amallar qolgan ekan, amalni takrorlaydi. Har bir qiymat shu
maksimumga yetgach, keyingi har bir amal joriy minimumni yangi
maksimumga aylantiradi, shuning uchun har n amal har bir
qiymatni bir marta ko'paytiradi. Qolgan amallar to'liq
aylanalar va qoldiqqa bo'linadi, va modulli darajaga
ko'tarish shu ko'paytirishlarni qo'llaydi.
"""


from typing import List
import heapq


class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        mod = 10**9 + 7
        n = len(nums)
        if multiplier == 1:
            return [x % mod for x in nums]
        heap = [(x, i) for i, x in enumerate(nums)]
        heapq.heapify(heap)
        mx = max(nums)
        while k and heap[0][0] < mx:
            x, i = heapq.heappop(heap)
            heapq.heappush(heap, (x * multiplier, i))
            k -= 1
        heap.sort()
        ans = [0] * n
        for rank, (x, i) in enumerate(heap):
            times = k // n + (1 if rank < k % n else 0)
            ans[i] = x * pow(multiplier, times, mod) % mod
        return ans
