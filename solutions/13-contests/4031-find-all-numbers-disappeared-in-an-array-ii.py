"""
4031. Find All Numbers Disappeared in an Array II
https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array-ii/

Pattern: Hash set + contiguous missing ranges
Time: O(n + U − L)  Space: O(n)
Missing integers in [lower, upper]; group consecutive misses into
[start, end] ranges, increasing. n, upper ≤ 1e5.

EN:
Put nums in a set. Scan i from lower to upper. Skip values that appear.
When a missing value starts, remember start and advance while the next
integers are also missing and still ≤ upper. Append [start, i − 1].
If every value in the range appears, the result stays empty.

UZ:
nums ni to'plamga solamiz. i ni lower dan upper gacha yuramiz. Bor
qiymatlarni o'tkazib yuboramiz. Yo'qolgan qiymat boshlanganda start ni
eslab, keyingi sonlar ham yo'q va ≤ upper bo'lguncha oldinga siljiymiz.
[start, i − 1] ni qo'shamiz. Oraliqdagi hamma son bor bo'lsa, javob
bo'sh qoladi.
"""

from typing import List


class Solution:
    def findDisappearedNumbers(
        self, nums: List[int], lower: int, upper: int
    ) -> List[List[int]]:
        present = set(nums)
        ans: list[list[int]] = []
        i = lower
        while i <= upper:
            if i in present:
                i += 1
                continue
            start = i
            while i <= upper and i not in present:
                i += 1
            ans.append([start, i - 1])
        return ans
