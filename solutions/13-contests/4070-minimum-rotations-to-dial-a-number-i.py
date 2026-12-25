"""
4070. Minimum Rotations to Dial a Number I
https://leetcode.com/problems/minimum-rotations-to-dial-a-number-i/

Pattern: Shortest circular step between consecutive digits
Time: O(1)  Space: O(1)
The dial holds digits 0 through 9 in a circle. Dial each digit of s
by rotating to the nearer neighbor path. s has length 10.

EN:
Start at 0. For each digit, the cost is the smaller of the clockwise
and counterclockwise distances on the circle of 10 digits. Add that
cost and move the pointer to the digit just dialed.

UZ:
0 dan boshlaymiz. Har bir raqam uchun narx 10 raqamli aylanada
soat yo'nalishi va teskari masofaning kichigidir. Shu narxni
qo'shamiz va ko'rsatkichni endi terilgan raqamga o'tkazamiz.
"""

class Solution:
    def minRotations(self, s: str) -> int:
        pos = 0
        ans = 0
        for ch in s:
            d = ord(ch) - 48
            diff = abs(d - pos)
            ans += min(diff, 10 - diff)
            pos = d
        return ans
