"""
3287. Find the Maximum Sequence Value of Array
https://leetcode.com/problems/find-the-maximum-sequence-value-of-array/

Pattern: Prefix and suffix OR masks, then XOR the two halves
Time: O(n * k * 128 + n * 128^2)  Space: O(n * k)
A subsequence of length 2k is split into two halves of k.
Its value is the OR of the first half XOR the OR of the second.
Return the maximum value. n ≤ 400, nums[i] < 128.

EN:
The first k chosen values all lie before the last k chosen
values, so some cut separates the two halves. For every
prefix, a bitmask records which OR values can be made with
exactly c elements. The same masks are built for every suffix.
At each cut that leaves at least k elements on both sides,
every reachable left OR is XORed with every reachable right
OR, and the largest XOR is the answer.

UZ:
Tanlangan birinchi k ta qiymat oxirgi k ta qiymatdan oldin
turadi, shuning uchun biror kesim ikki yarmini ajratadi.
Har bir prefiks uchun bitmask aynan c ta element bilan
qaysi OR qiymatlarini yasash mumkinligini saqlaydi. Xuddi
shu maskalar har bir suffiks uchun ham quriladi. Ikkala
tomonda kamida k ta element qoldiradigan har bir kesimda
yetib boriladigan har bir chap OR har bir o'ng OR bilan
XOR qilinadi va eng katta XOR javob bo'ladi.
"""


from typing import List


class Solution:
    def maxValue(self, nums: List[int], k: int) -> int:
        n = len(nums)
        # left[i][c] bitmask of OR values using exactly c elements from nums
        left = [[0] * (k + 1) for _ in range(n + 1)]
        left[0][0] = 1
        for i, x in enumerate(nums):
            for c in range(k + 1):
                left[i + 1][c] = left[i][c]
            for c in range(k):
                bits = left[i][c]
                v = 0
                while bits:
                    if bits & 1:
                        left[i + 1][c + 1] |= 1 << (v | x)
                    bits >>= 1
                    v += 1

        right = [[0] * (k + 1) for _ in range(n + 1)]
        right[n][0] = 1
        for i in range(n - 1, -1, -1):
            x = nums[i]
            for c in range(k + 1):
                right[i][c] = right[i + 1][c]
            for c in range(k):
                bits = right[i + 1][c]
                v = 0
                while bits:
                    if bits & 1:
                        right[i][c + 1] |= 1 << (v | x)
                    bits >>= 1
                    v += 1

        ans = 0
        for i in range(k, n - k + 1):
            left_bits = left[i][k]
            right_bits = right[i][k]
            x = 0
            lb = left_bits
            while lb:
                if lb & 1:
                    y = 0
                    rb = right_bits
                    while rb:
                        if rb & 1:
                            ans = max(ans, x ^ y)
                        rb >>= 1
                        y += 1
                lb >>= 1
                x += 1
        return ans
