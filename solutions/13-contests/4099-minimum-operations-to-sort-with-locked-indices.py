"""
4099. Minimum Operations to Sort With Locked Indices
https://leetcode.com/problems/minimum-operations-to-sort-with-locked-indices/

Pattern: Locked barriers and inversion count
Time: O(n²)  Space: O(n)
Sort a permutation with adjacent unlocked swaps and at most k unlocks.
n ≤ 2000, so counting inversions inside each open segment is enough.

EN:
A locked index can stay locked only when it already holds its sorted
value i + 1 and the values on the still-open prefix before it are
exactly the missing prefix values. Such an index is a barrier: nothing
from its left can cross it, and the segment after the previous barrier
can be sorted on its own. A locked index that fails this test must be
unlocked, otherwise the permutation on that side cannot reach its
targets. If any open run between chosen barriers does not contain
exactly the values that belong there, sorting is impossible.

Every remaining locked index must be unlocked, because a locked cell
cannot take part in a swap. If that unlock count exceeds k, return -1.
After those unlocks, each open segment is free, and the swaps needed
inside it equal the inversion count of that segment: every adjacent
swap removes exactly one inversion. The answer is unlocks plus the
sum of those inversions.

UZ:
Qulflangan indeks faqat allaqachon o'z tartiblangan qiymati i + 1 da
tursa va undan oldingi ochiq prefiksdagi qiymatlar aynan yetishmayotgan
prefiks qiymatlari bo'lsa qulflangan qolishi mumkin. Bunday indeks
to'siq: chapdagi hech narsa undan o'tolmaydi va oldingi to'siqdan
keyingi segment mustaqil tartiblanadi. Bu shartdan o'tmagan qulflangan
indeksni ochish shart, aks holda o'sha tomondagi permutatsiya o'z
maqsadlariga yetolmaydi. Tanlangan to'siqlar orasidagi ochiq bo'lak
aynan o'ziga tegishli qiymatlarni tutmasa, tartiblash mumkin emas.

Qolgan har bir qulflangan indeks ochilishi kerak, chunki qulflangan
katak almashtirishda qatnasholmaydi. Ochishlar soni k dan oshsa -1
qaytaramiz. Shu ochishlardan keyin har bir ochiq segment erkin, va
undagi kerakli almashtirishlar shu segment inversiyalari soniga teng:
har qo'shni almashtirish aynan bitta inversiyani yo'qotadi. Javob
ochishlar va shu inversiyalar yig'indisi.
"""


class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        n = len(nums)

        def feasible(a: int, b: int) -> bool:
            if a > b:
                return True
            seg = nums[a : b + 1]
            return min(seg) == a + 1 and max(seg) == b + 1

        barriers = [-1]
        last = -1
        kept = 0
        for i in range(n):
            if locked[i] and nums[i] == i + 1 and feasible(last + 1, i - 1):
                barriers.append(i)
                last = i
                kept += 1
        if not feasible(last + 1, n - 1):
            return -1
        barriers.append(n)
        unlocks = sum(locked) - kept
        if unlocks > k:
            return -1
        inv = 0
        for left_b, right_b in zip(barriers, barriers[1:]):
            seg = nums[left_b + 1 : right_b]
            for i in range(len(seg)):
                vi = seg[i]
                for j in range(i + 1, len(seg)):
                    if vi > seg[j]:
                        inv += 1
        return unlocks + inv
