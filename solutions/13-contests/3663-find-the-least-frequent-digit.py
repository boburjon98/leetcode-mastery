"""
3663. Find The Least Frequent Digit
https://leetcode.com/problems/find-the-least-frequent-digit/

Pattern: Count digits and keep the rarest smallest
Time: O(log n)  Space: O(1)
Return the digit that appears least often in n. If several digits
share that lowest frequency, return the smallest of them.
1 ≤ n ≤ 2^31 - 1.

EN:
Count how many times each decimal digit appears in n. Scan digits
from 0 to 9 and keep a digit only when it appears and its count is
strictly smaller than the best count so far. The first digit that
reaches the lowest frequency is the smallest such digit.

UZ:
n dagi har bir o'nlik raqam necha marta uchrashini sanaymiz.
Raqamlarni 0 dan 9 gacha ko'rib chiqamiz va raqam faqat uchragan
hamda uning soni hozirgi eng yaxshi sondan qat'iy kichik bo'lsa
saqlanadi. Eng past chastotaga birinchi yetgan raqam shunday
raqamlarning eng kichigidir.
"""

class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        freq = [0] * 10
        for ch in str(n):
            freq[ord(ch) - 48] += 1
        best_d = 0
        best_f = 10**9
        for d in range(10):
            if freq[d] and freq[d] < best_f:
                best_f = freq[d]
                best_d = d
        return best_d
