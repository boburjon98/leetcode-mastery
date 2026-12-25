"""
3664. Two-Letter Card Game
https://leetcode.com/problems/two-letter-card-game/

Pattern: Pair cards that contain x, using the double card last
Time: O(n)  Space: O(1)
A move removes two cards that both contain x and differ in
exactly one position. Return the maximum number of moves.
cards ≤ 1e5, and every letter is between a and j.

EN:
Cards equal to xx can pair with a card that has x on only one
side, but two copies of xx are identical and cannot pair with
each other. Cards with x only on the left pair with each other
when their other letters differ, and the same holds for cards
with x only on the right. The xx cards are assigned across
the two sides first. Whatever remains on a side is paired
internally after the most frequent letter is reduced, because
identical cards cannot pair.

UZ:
xx ga teng kartalar x faqat bir tomonda bo'lgan karta bilan
juft bo'la oladi, lekin xx ning ikki nusxasi bir xil va
o'zaro juft bo'la olmaydi. x faqat chapda bo'lgan kartalar
boshqa harflari farq qilganda o'zaro juft bo'ladi, va x faqat
o'ngda bo'lgan kartalar uchun ham shunday. xx kartalar avval
ikki tomonga taqsimlanadi. Tomonda qolganlari eng ko'p
uchraydigan harf kamaytirilgach ichkarida juftlanadi, chunki
bir xil kartalar juft bo'la olmaydi.
"""


from typing import List


class Solution:
    def score(self, cards: List[str], x: str) -> int:
        left = [0] * 26
        right = [0] * 26
        both = 0
        for card in cards:
            if card[0] == x and card[1] == x:
                both += 1
            elif card[0] == x:
                left[ord(card[1]) - 97] += 1
            elif card[1] == x:
                right[ord(card[0]) - 97] += 1

        def side_score(counts, both_used):
            counts = sorted(counts, reverse=True)
            left_remove = both_used
            i = 0
            while left_remove and i < len(counts):
                take = min(counts[i], left_remove)
                counts[i] -= take
                left_remove -= take
                i += 1
            total = sum(counts)
            mx = max(counts) if counts else 0
            internal = min(total // 2, total - mx) if total else 0
            return both_used + internal

        left_total = sum(left)
        right_total = sum(right)
        best = 0
        for used_left in range(min(both, left_total) + 1):
            used_right = min(both - used_left, right_total)
            best = max(best, side_score(left, used_left) + side_score(right, used_right))
        return best
