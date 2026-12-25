"""
3723. Maximize Sum of Squares of Digits
https://leetcode.com/problems/maximize-sum-of-squares-of-digits/

Pattern: Greedy largest digits from the left
Time: O(num)  Space: O(num)
Build a num-digit string whose digits sum to sum and whose
squared digits add up to as much as possible. If several
strings share that score, return the largest one. Return
"" when no such string exists. num ≤ 2e5.

EN:
A digit square grows faster than the digit itself, so the
score is largest when the digit sum is packed into as few
large digits as possible. If sum is outside 1..9*num, no
answer exists. Otherwise fill digits from the left, always
taking the largest digit that still leaves a feasible
remainder. That produces non-increasing digits, so the
same digits also form the largest integer with that score.

UZ:
Raqam kvadrati raqamning o'zidan tezroq o'sadi, shuning
uchun raqamlar yig'indisi imkon qadar kam va katta
raqamlarga yig'ilganda ball eng katta bo'ladi. Agar sum
1..9*num oralig'ida bo'lmasa, javob yo'q. Aks holda
raqamlarni chapdan to'ldiramiz va har doim qolgan
yig'indini buzmaydigan eng katta raqamni olamiz. Bu
kamayib boruvchi raqamlar beradi, shuning uchun xuddi shu
raqamlar shu balldagi eng katta sonni ham hosil qiladi.
"""


class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if sum < 1 or sum > 9 * num:
            return ""
        digits = []
        left = sum
        for _ in range(num):
            d = 9 if left >= 9 else left
            digits.append(d)
            left -= d
        return "".join(str(d) for d in digits)
