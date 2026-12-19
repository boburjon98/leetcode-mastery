"""
3940. Limit Occurrences in Sorted Array
https://leetcode.com/problems/limit-occurrences-in-sorted-array/

Pattern: Run-length cap on a sorted scan
Time: O(n)  Space: O(n)
Keep at most k copies of each value in a sorted array, preserving
order. n ≤ 100.

EN:
Because the array is sorted, equal values form one contiguous run.
Walk the array and count the current run. Keep a value when it
starts a new run, and keep a repeated value only while the run
count is still below k. The result keeps every distinct value and
caps longer runs at exactly k copies.

UZ:
Massiv saralanganligi uchun teng qiymatlar bitta uzluksiz yurish
hosil qiladi. Massivni yurib joriy yurishni sanaymiz. Qiymat yangi
yurishni boshlaganda saqlanadi, takroriy qiymat esa yurish soni
hali k dan kichik bo'lgandagina saqlanadi. Natija har bir noyob
qiymatni saqlaydi va uzunroq yurishlarni aynan k nusxada
cheklaydi.
"""


class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        out = []
        count = 0
        prev = None
        for x in nums:
            if x != prev:
                prev = x
                count = 1
                out.append(x)
            elif count < k:
                count += 1
                out.append(x)
        return out
