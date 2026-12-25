"""
4055. Count Shadow Pairs II
https://leetcode.com/problems/count-shadow-pairs-ii/

Pattern: Coord-compress by value + merge of index lists + mono stacks
Time: O(n log n)  Space: O(n)

EN:
A shadow pair (i,j) has nums[i] < nums[j] and no mid-range value strictly
between them in (i,j). Group indices by increasing distinct values, then
repeatedly merge adjacent groups (like merge-sort on value ranks). When
merging a lower-value index list into a higher-value one, mono stacks count
how many left indices can pair with each right index without a forbidden
mid value already present in the merged lower band. Each cross pair of ranks
is counted once across the tournament of merges.

UZ:
Shadow juft (i,j): nums[i] < nums[j] va (i,j) ichida ular orasidagi qiymat
yo'q. Indekslarni o'suvchi distinct qiymatlar bo'yicha guruhlab, qo'shni
guruhlarni merge-sort uslubida birlashtiramiz. Past qiymatli indeks listni
yuqoriga qo'shganda, mono stacklar har o'ng indeks uchun taqiqlangan o'rta
qiymatsiz nechta chap juftlashishini hisoblaydi. Har rank juftligi bir marta
hisoblanadi.
"""

from typing import List


class Solution:
    def shadowPairs(self, nums: List[int]) -> int:
        def merge_and_count(left: List[int], right: List[int]):
            merged: list[int] = []
            cnt = 0
            stk1: list[int] = []
            stk2: list[list[int]] = []
            i = 0
            for idx in right:
                while i < len(left) and left[i] < idx:
                    while stk1 and stk1[-1] < nums[left[i]]:
                        stk1.pop()
                    if stk2:
                        stk2[-1][1] = min(stk2[-1][1], len(stk1))
                    stk1.append(nums[left[i]])
                    merged.append(left[i])
                    i += 1
                while stk2 and stk2[-1][0] >= nums[idx]:
                    base = stk2.pop()[1]
                    if stk2:
                        stk2[-1][1] = min(stk2[-1][1], base)
                cnt += len(stk1) - (stk2[-1][1] if stk2 else 0)
                stk2.append([nums[idx], len(stk1)])
                merged.append(idx)
            merged.extend(left[i:])
            return merged, cnt

        val_to_idx = {x: i for i, x in enumerate(sorted(set(nums)))}
        groups: list[list[int]] = [[] for _ in range(len(val_to_idx))]
        for i, x in enumerate(nums):
            groups[val_to_idx[x]].append(i)

        result = 0
        while len(groups) != 1:
            new_groups: list[list[int]] = []
            for i in range(0, len(groups) - 1, 2):
                merged, cnt = merge_and_count(groups[i], groups[i + 1])
                result += cnt
                new_groups.append(merged)
            if len(groups) % 2:
                new_groups.append(groups[-1])
            groups = new_groups
        return result
