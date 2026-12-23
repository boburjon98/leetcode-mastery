"""
3857. Minimum Cost to Split into Ones
https://leetcode.com/problems/minimum-cost-to-split-into-ones/

Pattern: Every split order costs n * (n - 1) // 2
Time: O(1)  Space: O(1)
Splitting x into a and b costs a * b. Split n into n ones with
minimum total cost. 1 ≤ n ≤ 500.

EN:
Any sequence of splits ends with n ones. The total cost equals
the sum of products of every pair of final ones, because each
pair is separated by exactly one split and contributes 1. There
are n * (n - 1) / 2 such pairs, so that product sum is the cost.

UZ:
Har qanday bo'lish ketma-ketligi n ta bir bilan tugaydi. Umumiy
narx yakuniy birlarning har bir jufti ko'paytmalari yig'indisiga
teng, chunki har bir juft aynan bitta bo'lishda ajraladi va 1
qo'shadi. Bunday juftlar n * (n - 1) / 2 ta, shuning uchun shu
yig'indi narxdir.
"""


class Solution:
    def minCost(self, n: int) -> int:
        return n * (n - 1) // 2
