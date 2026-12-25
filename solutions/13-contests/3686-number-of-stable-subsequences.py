"""
3686. Number of Stable Subsequences
https://leetcode.com/problems/number-of-stable-subsequences/

Pattern: Count stable subsequences by ending parity run length
Time: O(n)  Space: O(1)
A subsequence is stable when it never has three consecutive
elements of the same parity. n ≤ 1e5. Answer modulo 1e9+7.

EN:
Keep four counts: subsequences that end with exactly one even,
exactly two evens, exactly one odd, and exactly two odds. A new
even can start a subsequence, or follow any subsequence that ends
in an odd. It can also follow a subsequence that ends in exactly
one even, which creates a run of two. It cannot follow a run of
two evens. The odd case is symmetric. The answer is the sum of
the four counts.

UZ:
To'rtta hisob saqlanadi: aynan bitta juft, aynan ikkita juft,
aynan bitta toq va aynan ikkita toq bilan tugaydigan
ketma-ketliklar. Yangi juft son yangi ketma-ketlik boshlashi yoki
toq bilan tugagan istalgan ketma-ketlikka qo'shilishi mumkin. U
aynan bitta juft bilan tugagan ketma-ketlikka ham qo'shilib,
ikkilik yugurish hosil qiladi. Ikki juftlik yugurishidan keyin
qo'shila olmaydi. Toq holat simmetrik. Javob to'rtta hisobning
yig'indisidir.
"""

from typing import List


class Solution:
    def countStableSubsequences(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        e1 = e2 = o1 = o2 = 0
        for x in nums:
            if x % 2 == 0:
                ne1 = (1 + o1 + o2) % mod
                ne2 = e1
                e1 = (e1 + ne1) % mod
                e2 = (e2 + ne2) % mod
            else:
                no1 = (1 + e1 + e2) % mod
                no2 = o1
                o1 = (o1 + no1) % mod
                o2 = (o2 + no2) % mod
        return (e1 + e2 + o1 + o2) % mod
