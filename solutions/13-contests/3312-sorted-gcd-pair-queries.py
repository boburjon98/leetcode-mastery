"""
3312. Sorted GCD Pair Queries
https://leetcode.com/problems/sorted-gcd-pair-queries/

Pattern: Count pairs by exact GCD, then binary search the sorted list
Time: O(M log M + q log M)  Space: O(M)
Answer each query with the GCD at that index in the sorted list
of all pair GCDs. n ≤ 1e5, nums[i] ≤ 5e4, M = max(nums).

EN:
Build a frequency table of the values. For each d, count how
many numbers are divisible by d. Those numbers form
cnt[d] * (cnt[d] - 1) / 2 pairs whose GCD is a multiple of d.
Walk d from large to small and subtract the pairs whose GCD is
a larger multiple of d. What remains is the number of pairs
whose GCD is exactly d. Prefix sums then say how many sorted
pair GCDs are at most d. A query index lands on the smallest d
whose prefix is greater than that index.

UZ:
Qiymatlar chastota jadvalini quramiz. Har bir d uchun d ga
bo'linadigan sonlar sonini sanaymiz. Bu sonlar GCD si d ning
karralisi bo'lgan cnt[d] * (cnt[d] - 1) / 2 juftlik hosil
qiladi. d ni kattadan kichikka yurib, GCD si d ning kattaroq
karralisi bo'lgan juftliklarni ayiramiz. Qolgani GCD si aynan
d bo'lgan juftliklar soni. Prefiks yig'indilar keyin tartiblangan
juft GCD laridan nechtasi d dan oshmasligini aytadi. So'rov
indeksi prefiksi shu indeksdan katta bo'lgan eng kichik d ga
tushadi.
"""

from typing import List
import bisect


class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        mx = max(nums)
        freq = [0] * (mx + 1)
        for v in nums:
            freq[v] += 1

        cnt = [0] * (mx + 1)
        for d in range(1, mx + 1):
            for multiple in range(d, mx + 1, d):
                cnt[d] += freq[multiple]

        exact = [0] * (mx + 1)
        for d in range(mx, 0, -1):
            pairs = cnt[d] * (cnt[d] - 1) // 2
            for multiple in range(2 * d, mx + 1, d):
                pairs -= exact[multiple]
            exact[d] = pairs

        pref = [0] * (mx + 1)
        for d in range(1, mx + 1):
            pref[d] = pref[d - 1] + exact[d]

        return [bisect.bisect_right(pref, q) for q in queries]
