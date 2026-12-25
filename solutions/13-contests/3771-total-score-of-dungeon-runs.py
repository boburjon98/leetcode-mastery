"""
3771. Total Score of Dungeon Runs
https://leetcode.com/problems/total-score-of-dungeon-runs/

Pattern: Prefix damage, count valid starts by bisect
Time: O(n log n)  Space: O(n)
For every start room j, walk rooms j..n without skipping and
score a room when remaining HP meets its requirement. Return
the sum of those scores. n ≤ 1e5, hp ≤ 1e9.

EN:
If a run starts at room j and reaches room i, remaining HP is
hp - (prefix[i] - prefix[j - 1]). Room i scores when that value
is at least requirement[i], which rearranges to
prefix[j - 1] >= requirement[i] - hp + prefix[i]. For each end
room i, count how many earlier prefixes meet that threshold
with a binary search on the monotone prefix array, then sum
those counts.

UZ:
Agar yugurish j xonasidan boshlanib i xonasiga yetib borsa,
qolgan HP hp - (prefix[i] - prefix[j - 1]) bo'ladi. i xonasi
shu qiymat requirement[i] dan kam bo'lmaganda ball beradi, bu
prefix[j - 1] >= requirement[i] - hp + prefix[i] ga aylanadi.
Har bir oxirgi i xona uchun oldingi prefikslardan shu
chegarani qanoatlantiruvchilarini monoton prefiks massivida
ikkilik qidiruv bilan sanab, shu sonlarni yig'amiz.
"""

from typing import List


class Solution:
    def totalScore(self, hp: int, damage: List[int], requirement: List[int]) -> int:
        import bisect

        n = len(damage)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + damage[i]
        ans = 0
        for i in range(1, n + 1):
            need = requirement[i - 1] - hp + prefix[i]
            # count prefix[0..i-1] >= need
            ans += i - bisect.bisect_left(prefix, need, 0, i)
        return ans
