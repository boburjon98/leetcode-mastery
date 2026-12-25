"""
3996. Even Number of Knight Moves
https://leetcode.com/problems/even-number-of-knight-moves/

Pattern: Knight move color parity
Time: O(1)  Space: O(1)
A knight move changes x+y by an odd amount, so it always flips the
square color. The board is 8 by 8, and a knight can reach every square.

EN:
Each knight move flips the parity of the coordinate sum, which is the
square color. An even number of moves therefore ends on a square of
the same color as the start. On this board every square is reachable,
and every path between two squares of the same color has even length.
Return whether the start and the target have the same color parity.

UZ:
Har bir ot yurishi koordinatalar yig'indisining juft-toqligini, ya'ni
katak rangini o'zgartiradi. Juft sondagi yurish shuning uchun
boshlanish bilan bir xil rangdagi katakka keladi. Bu taxtada har bir
katakka yetib borish mumkin, va bir xil rangdagi ikki katak orasidagi
har bir yo'l juft uzunlikka ega. Boshlanish va maqsad bir xil rang
juftligiga egami, shuni qaytaramiz.
"""


class Solution:
    def canReach(self, start: list[int], target: list[int]) -> bool:
        return (start[0] + start[1]) % 2 == (target[0] + target[1]) % 2
