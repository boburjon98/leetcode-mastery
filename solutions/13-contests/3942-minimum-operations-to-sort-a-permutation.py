"""
3942. Minimum Operations to Sort a Permutation
https://leetcode.com/problems/minimum-operations-to-sort-a-permutation/

Pattern: Cyclic rotation / reverse check
Time: O(n)  Space: O(1)
Only left rotations and full reversals are allowed. Sort a permutation
of 0..n-1, or return -1. n ≤ 1e5.

EN:
A left rotation preserves cyclic order, and a reverse flips it. The array
can be sorted only when it is already a rotation of 0,1,...,n-1 or a
rotation of the reversed identity. Detect those two shapes with modular
neighbor checks. If the values increase around the cycle, let k be the
first value: zero rotations when k is 0, otherwise the cheaper of k
left rotations or a reverse, n - k rotations, and a reverse. If the
values decrease around the cycle, the distance that brings 0 to the front
after one reverse is (n - 1 - nums[0]) % n; return the cheaper of doing
that reverse-and-rotate plan or rotating first and then reversing.

UZ:
Chapga aylantirish siklik tartibni saqlaydi, teskari aylantirish esa uni
ag'daradi. Massiv faqat 0,1,...,n-1 ning aylanishi yoki teskari
identitetning aylanishi bo'lsa saralanadi. Bu ikki shaklni modulli
qo'shni tekshiruv bilan aniqlaymiz. Qiymatlar sikl bo'ylab o'ssa, k
birinchi qiymat: k = 0 da 0 amal, aks holda k marta aylantirish yoki
teskari, n - k aylantirish va yana teskari qilishdan arzonrog'i.
Qiymatlar kamaysa, bitta teskaridan keyin 0 ni oldinga keltirish masofasi
(n - 1 - nums[0]) % n; teskari-aylantirish yoki avval aylantirib keyin
teskari qilishdan arzonrog'ini qaytaramiz.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        inc = all(nums[(i + 1) % n] == (nums[i] + 1) % n for i in range(n))
        dec = all(nums[(i + 1) % n] == (nums[i] - 1) % n for i in range(n))
        if not inc and not dec:
            return -1
        if inc:
            k = nums[0]
            if k == 0:
                return 0
            return min(k + 2, n - k)
        k = (n - 1 - nums[0]) % n
        return min(k + 1, n - k + 1)
