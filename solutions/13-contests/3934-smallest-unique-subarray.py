"""
3934. Smallest Unique Subarray
https://leetcode.com/problems/smallest-unique-subarray/

Pattern: Binary search the length and count rolling hashes
Time: O(n log n)  Space: O(n)
Find the shortest subarray that is not identical to any other
subarray of the same length. n ≤ 1e5, nums[i] ≤ 1e5.

EN:
The shortest unique length can be binary searched. If some
subarray of length L occurs once, extending it by one element
still leaves a subarray that occurs once, so every longer length
also works. For a candidate length, roll a double hash across
every window and count the hashes. The length works when at
least one hash appears once. The search returns the smallest
length that works. The whole array always works, because it
appears only once.

UZ:
Eng qisqa noyob uzunlikni ikkilik qidiruv bilan topamiz. Agar
L uzunlikdagi biror qismmassiv bir marta uchrasa, uni bitta
elementga uzaytirish ham bir marta uchraydigan qismmassiv
qoldiradi, shuning uchun undan uzun har bir uzunlik ham ishlaydi.
Nomzod uzunlik uchun har bir oynadan ikki xeshni siljitib,
xeshlar sonini sanaymiz. Kamida bitta xesh bir marta uchrasa,
uzunlik ishlaydi. Qidiruv ishlaydigan eng kichik uzunlikni
qaytaradi. Butun massiv har doim ishlaydi, chunki u faqat bir
marta uchraydi.
"""

from typing import List


class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        MOD1 = (1 << 61) - 1
        MOD2 = 10**9 + 7
        BASE1 = 911382323
        BASE2 = 972663749

        def has_unique(length: int) -> bool:
            h1 = h2 = 0
            p1 = pow(BASE1, length, MOD1)
            p2 = pow(BASE2, length, MOD2)
            counts = {}
            for i, x in enumerate(nums):
                h1 = (h1 * BASE1 + x) % MOD1
                h2 = (h2 * BASE2 + x) % MOD2
                if i >= length:
                    old = nums[i - length]
                    h1 = (h1 - old * p1) % MOD1
                    h2 = (h2 - old * p2) % MOD2
                if i >= length - 1:
                    key = (h1, h2)
                    counts[key] = counts.get(key, 0) + 1
            return any(v == 1 for v in counts.values())

        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
