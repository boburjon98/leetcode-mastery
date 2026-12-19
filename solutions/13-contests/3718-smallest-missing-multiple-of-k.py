"""
3718. Smallest Missing Multiple of K
https://leetcode.com/problems/smallest-missing-multiple-of-k/

Pattern: Set membership scan of successive multiples
Time: O(n + M/k)  Space: O(n)
Find the smallest positive multiple of k that does not appear in nums.
n, nums[i], and k are at most 100, so walking multiples is enough.

EN:
Put every array value into a set. Start at k and keep adding k while
the current multiple is already in the set. The first multiple that is
missing is the answer.

UZ:
Massivdagi har qiymatni to'plamga joylaymiz. k dan boshlab, joriy
karrali to'plamda bo'lsa k ni qo'shib boramiz. Yo'q bo'lgan birinchi
karrali javob.
"""


class Solution:
    def missingMultiple(self, nums: list[int], k: int) -> int:
        seen = set(nums)
        x = k
        while x in seen:
            x += k
        return x
