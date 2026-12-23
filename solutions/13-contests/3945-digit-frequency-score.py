"""
3945. Digit Frequency Score
https://leetcode.com/problems/digit-frequency-score/

Pattern: Count digits, then weight each digit by its frequency
Time: O(log n)  Space: O(1)
Score n by summing digit * frequency over the digits of n.
1 ≤ n ≤ 1e9.

EN:
Peel decimal digits from n and count how often each digit from
0 through 9 appears. The score adds, for every digit, the digit
value multiplied by that count. A digit that never appears
contributes nothing, and the digit 0 also contributes nothing
even when it appears.

UZ:
n dan o'nlik raqamlarni ajratamiz va 0 dan 9 gacha har bir raqam
necha marta uchrashini sanaymiz. Ball har bir raqam uchun raqam
qiymatini shu sanoqqa ko'paytirib qo'shadi. Umuman uchramagan
raqam hech narsa qo'shmaydi, 0 raqami esa uchraganda ham hech
narsa qo'shmaydi.
"""


class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        freq = [0] * 10
        while n:
            freq[n % 10] += 1
            n //= 10
        return sum(d * freq[d] for d in range(10))
