"""
3830. Longest Alternating Subarray After Removing At Most One Element
https://leetcode.com/problems/longest-alternating-subarray-after-removing-at-most-one-element/

Pattern: Alternating runs with one join
Time: O(n)  Space: O(n)
After deleting at most one element, take the longest subarray whose
adjacent comparisons strictly alternate. n ≤ 1e5.

EN:
A run is alternating when every pair of neighboring comparisons has
opposite directions, and equal neighbors break the run. Compute two
arrays. end[i] is the longest alternating subarray that ends at i, and
start[i] is the longest one that starts at i. The best answer with no
deletion is the maximum of end.

A useful deletion removes one interior index i and makes nums[i - 1]
adjacent to nums[i + 1]. If those two values are equal, the join fails.
Otherwise the new comparison has a direction. The left side can keep
the whole run ending at i - 1 only when that run already has a last
comparison and that comparison points the opposite way from the join;
otherwise only nums[i - 1] itself can sit beside the join. The right
side is symmetric with the run starting at i + 1. Adding the two sides
gives the longest alternating subarray that uses this deletion. Trying
every interior deletion and keeping the no-deletion maximum is linear.

UZ:
Yugurish qo'shni taqqoslashlar qarama-qarshi yo'nalishda bo'lganda
alternating, teng qo'shnilar esa yugurishni uzadi. Ikki massiv
hisoblaymiz. end[i] — i da tugaydigan eng uzun alternating qismmassiv,
start[i] — i da boshlanadigani. O'chirishsiz eng yaxshi javob end
ning maksimumi.

Foydali o'chirish ichki i indeksini olib, nums[i - 1] va nums[i + 1]
ni qo'shni qiladi. Bu ikki qiymat teng bo'lsa, ulanish yiqiladi.
Aks holda yangi taqqoslashning yo'nalishi bor. Chap tomon i - 1 da
tugaydigan butun yugurishni faqat unda oxirgi taqqoslash bo'lsa va u
ulanishga teskari bo'lsa saqlaydi; aks holda ulanish yonida faqat
nums[i - 1] ning o'zi tura oladi. O'ng tomon i + 1 dan boshlanadigan
yugurish bilan simmetrik. Ikki tomonni qo'shish shu o'chirishdagi eng
uzun alternating qismmassivni beradi. Har ichki o'chirishni va
o'chirishsiz maksimumni saqlash chiziqli.
"""


class Solution:
    def longestAlternating(self, nums: list[int]) -> int:
        n = len(nums)
        end = [1] * n
        for i in range(1, n):
            if nums[i] == nums[i - 1]:
                end[i] = 1
            elif end[i - 1] >= 2 and (nums[i - 1] > nums[i - 2]) != (nums[i] > nums[i - 1]):
                end[i] = end[i - 1] + 1
            else:
                end[i] = 2
        start = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] == nums[i + 1]:
                start[i] = 1
            elif start[i + 1] >= 2 and (nums[i + 1] > nums[i]) != (nums[i + 2] > nums[i + 1]):
                start[i] = start[i + 1] + 1
            else:
                start[i] = 2
        best = max(end)
        for i in range(1, n - 1):
            if nums[i - 1] == nums[i + 1]:
                continue
            join_up = nums[i + 1] > nums[i - 1]
            left = 1
            if end[i - 1] >= 2 and (nums[i - 1] > nums[i - 2]) != join_up:
                left = end[i - 1]
            right = 1
            if start[i + 1] >= 2 and (nums[i + 2] > nums[i + 1]) != join_up:
                right = start[i + 1]
            best = max(best, left + right)
        return best
