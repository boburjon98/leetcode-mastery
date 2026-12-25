"""
3685. Subsequence Sum After Capping Elements
https://leetcode.com/problems/subsequence-sum-after-capping-elements/

Pattern: Grow a subset-sum knapsack as the cap rises
Time: O(n k)  Space: O(k)
For each cap x from 1 to n, replace every value by min(value, x)
and ask whether a subsequence sums to k. n, k ≤ 4000.

EN:
Count how many times each value appears. Process caps from 1
to n. When the cap becomes x, every element equal to x keeps
the value x, so add those elements to a subset-sum table of
the values that are already at most x. Elements still larger
than x all become x. After the table is updated, the cap can
reach k exactly when some reachable table sum plus a multiple
of x, using at most those remaining elements, equals k.

UZ:
Har bir qiymat necha marta uchrashini sanaymiz. Chegaralarni
1 dan n gacha ko'rib chiqamiz. Chegara x bo'lganda x ga teng
har bir element x qiymatini saqlaydi, shuning uchun shu
elementlarni qiymati allaqachon x dan oshmaydiganlarning
qism yig'indi jadvaliga qo'shamiz. Hali x dan katta elementlar
ning hammasi x bo'ladi. Jadval yangilangach, chegara k ga
aniq yetadi, agar jadvaldagi yetib boriladigan yig'indi va
qolgan elementlar sonidan oshmaydigan x karralisi k ga teng
bo'lsa.
"""

from typing import List


class Solution:
    def subsequenceSumAfterCapping(self, nums: List[int], k: int) -> List[bool]:
        n = len(nums)
        freq = [0] * (n + 1)
        for v in nums:
            freq[v] += 1

        dp = [False] * (k + 1)
        dp[0] = True
        seen = 0
        ans = [False] * n
        for x in range(1, n + 1):
            for _ in range(freq[x]):
                for s in range(k, x - 1, -1):
                    if dp[s - x]:
                        dp[s] = True
            seen += freq[x]
            extra = n - seen
            reach = False
            for t in range(extra + 1):
                need = k - t * x
                if need < 0:
                    break
                if dp[need]:
                    reach = True
                    break
            ans[x - 1] = reach
        return ans
