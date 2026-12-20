"""
4048. Count Values With Equally Spaced Occurrences I
https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-i/

Pattern: Group indices, then test a length-3 arithmetic occurrence
Time: O(n)  Space: O(n)
A value is special when it appears exactly three times and those
indices are equally spaced. Return how many distinct special values
exist. n ≤ 100.

EN:
Collect the indices of every value. A value is special only when
that list has length 3 and the gap from the first index to the
second equals the gap from the second to the third. Count how many
values pass both checks.

UZ:
Har bir qiymatning indekslarini yig'amiz. Qiymat faqat shu ro'yxat
uzunligi 3 bo'lganda va birinchi indeksdan ikkinchisigacha bo'lgan
oraliq ikkinchidan uchinchisigacha bo'lgan oraliqqa teng bo'lganda
maxsusdir. Ikkala tekshiruvdan o'tgan qiymatlar sonini sanaymiz.
"""


class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        from collections import defaultdict

        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        ans = 0
        for arr in pos.values():
            if len(arr) == 3 and arr[1] - arr[0] == arr[2] - arr[1]:
                ans += 1
        return ans
