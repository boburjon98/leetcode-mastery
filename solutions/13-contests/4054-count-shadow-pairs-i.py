"""
4054. Count Shadow Pairs I
https://leetcode.com/problems/count-shadow-pairs-i/

Pattern: Non-decreasing mono stack + value frequencies
Time: O(n)  Space: O(n)
Harder twin 4055 needs merge of value-rank groups (n larger constraints /
different counting path).

EN:
Shadow pair (i,j): nums[i] < nums[j] and no mid k with nums[k] < nums[i].
Maintain a non-decreasing stack of prior values. Before pushing x, pop
strictly larger tops (they cannot be left ends for later rights that see x
as a dip). Then every remaining stack entry is a valid left for j at x,
except equals of x (need strict <). Add len(stack) - count[x].

UZ:
Shadow juft (i,j): nums[i] < nums[j] va o'rtada nums[k] < nums[i] yo'q.
Kamaymaydigan stack. x dan oldin undan kattalarni chiqaramiz. Qolganlar —
j=x uchun yaroqli chap uchlar; teng x lar (qat'iy < kerak) ayiriladi:
len(stack) - count[x].
"""

import collections
from typing import List


class Solution:
    def shadowPairs(self, nums: List[int]) -> int:
        result = 0
        stk: list[int] = []
        cnt: dict[int, int] = collections.defaultdict(int)
        for x in nums:
            while stk and stk[-1] > x:
                cnt[stk.pop()] -= 1
            result += len(stk) - cnt[x]
            cnt[x] += 1
            stk.append(x)
        return result
