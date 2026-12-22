"""
3847. Find the Score Difference in a Game
https://leetcode.com/problems/find-the-score-difference-in-a-game/

Pattern: Role swap on odd points and every sixth game
Time: O(n)  Space: O(1)
Two players take turns being active. Odd points swap the
active player, and every sixth game swaps again. Return
the first player's score minus the second player's score.
n ≤ 1000.

EN:
Walk the games in order and remember which player is
currently active, starting with the first player. Before
a game is scored, an odd point value swaps the active
player, and game indices 5, 11, 17, and so on swap again.
Both swaps can happen on the same game and cancel each
other. The player who is active after those swaps earns
that game's points. The answer is the first player's
total minus the second player's total.

UZ:
O'yinlarni tartib bilan aylanib, hozir kim faol ekanini
eslab qolamiz; boshida birinchi o'yinchi faol. O'yin
hisoblanishidan oldin toq ball faol o'yinchini
almashtiradi, 5, 11, 17 va shu kabi indekslar esa yana bir
marta almashtiradi. Ikkala almashtirish bir o'yinda
bo'lishi va bir-birini bekor qilishi mumkin. Shu
almashtirishlardan keyin faol bo'lgan o'yinchi shu o'yin
ballarini oladi. Javob birinchi o'yinchi jami ballidan
ikkinchi o'yinchi jami ballini ayirishdir.
"""

from typing import List


class Solution:
    def scoreDifference(self, nums: List[int]) -> int:
        first = 0
        second = 0
        active_first = True
        for i, x in enumerate(nums):
            if x % 2 == 1:
                active_first = not active_first
            if i % 6 == 5:
                active_first = not active_first
            if active_first:
                first += x
            else:
                second += x
        return first - second
