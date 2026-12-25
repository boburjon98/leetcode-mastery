"""
3654. Minimum Sum After Divisible Sum Deletions
https://leetcode.com/problems/minimum-sum-after-divisible-sum-deletions/

Pattern: Remainder DP on the smallest remaining prefix sum
Time: O(n)  Space: O(k)
Repeatedly delete a contiguous subarray whose sum is divisible
by k. Return the minimum sum left. n ≤ 1e5, k ≤ 1e5.

EN:
Every deletion removes a multiple of k, so the remainder of
the kept sum always matches the remainder of the original
prefix. best[r] stores the smallest remaining sum already
reached with remainder r. When the walk returns to a remainder
seen before, the segment since that earlier point sums to a
multiple of k and can be deleted, which drops the remaining
sum to that stored best. Keeping the new element is the other
choice, and the smaller of the two is recorded for the
remainder.

UZ:
Har bir o'chirish k ga karrali yig'indini olib tashlaydi,
shuning uchun qolgan yig'indining qoldig'i doim asl prefiks
qoldig'iga mos keladi. best[r] qoldiq r bilan allaqachon
erishilgan eng kichik qolgan yig'indini saqlaydi. Yurish
ilgari ko'rilgan qoldiqqa qaytganda, o'sha oldingi nuqtadan
beri bo'lgan kesma k ga karrali yig'indiga ega va uni
o'chirish mumkin, bu qolgan yig'indini o'sha saqlangan
eng yaxshi qiymatga tushiradi. Yangi elementni saqlash
boshqa tanlovdir, va ikkisidan kichigi shu qoldiq uchun
yoziladi.
"""


from typing import List


class Solution:
    def minArraySum(self, nums: List[int], k: int) -> int:
        quorlathin = (nums, k)
        nums, k = quorlathin
        INF = 10**30
        best = [INF] * k
        best[0] = 0
        cur = 0
        rem = 0
        for x in nums:
            cur += x
            rem = (rem + x) % k
            cur = min(cur, best[rem])
            best[rem] = min(best[rem], cur)
        return cur
