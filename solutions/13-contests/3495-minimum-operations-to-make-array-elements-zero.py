"""
3495. Minimum Operations to Make Array Elements Zero
https://leetcode.com/problems/minimum-operations-to-make-array-elements-zero/

Pattern: Count quartering steps, then pair the heaviest values
Time: O(q log R)  Space: O(1)
Each query builds nums = [l, l+1, ..., r]. One operation replaces
two chosen values by floor(value / 4). Return the sum of the
minimum operations needed to clear every query. q ≤ 1e5, r ≤ 1e9.

EN:
A value x needs floor(log4(x)) + 1 divisions by 4 to become 0.
Each operation can apply one division to two values, so a range
needs at least half of the total divisions, rounded up. It also
needs at least as many operations as the largest value, because
that value must be divided on its own schedule. The largest
value in [l, r] is r. Sum those range answers. The division
counts on [1, n] are constant on blocks [4^d, 4^(d+1) - 1], so a
prefix sum walks those blocks instead of every integer.

UZ:
x qiymati 0 bo'lishi uchun floor(log4(x)) + 1 marta 4 ga
bo'linishi kerak. Har bir amal ikkita qiymatga bitta bo'linish
beradi, shuning uchun oraliq kamida jami bo'linishlarning
yuqoriga yaxlitlangan yarmicha amal talab qiladi. U eng katta
qiymat talab qiladigan amallar sonidan ham kam bo'la olmaydi,
chunki bu qiymat o'z jadvali bo'yicha bo'linishi kerak. [l, r]
dagi eng katta qiymat r. Shu oraliq javoblarini qo'shamiz.
[1, n] dagi bo'linishlar soni [4^d, 4^(d+1) - 1] bloklarida
o'zgarmas, shuning uchun prefiks yig'indi har bir butun son
o'rniga shu bloklarni yuradi.
"""

from typing import List


class Solution:
    def minOperations(self, queries: List[List[int]]) -> int:
        def divisions(x: int) -> int:
            d = 0
            while x:
                x //= 4
                d += 1
            return d

        def prefix(n: int) -> int:
            if n <= 0:
                return 0
            total = 0
            start = 1
            depth = 1
            while start <= n:
                end = min(n, start * 4 - 1)
                total += (end - start + 1) * depth
                start *= 4
                depth += 1
            return total

        ans = 0
        for l, r in queries:
            total = prefix(r) - prefix(l - 1)
            ans += max(divisions(r), (total + 1) // 2)
        return ans
