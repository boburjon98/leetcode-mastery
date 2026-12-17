"""
3855. Sum of K-Digit Numbers in a Range
https://leetcode.com/problems/sum-of-k-digit-numbers-in-a-range/

Pattern: Math + modular fast power
Time: O(log k)  Space: O(1)
Sum all length-k digit strings with digits in [l,r] (leading 0 OK), mod 10^9+7.

EN:
    n = r-l+1 choices per position; digit sum S = (l+r)·n/2. Each place sees
    every digit n^(k-1) times. Place weights 1+10+…+10^(k-1) = (10^k-1)/9.
    Answer = S · n^(k-1) · (10^k-1) · 9⁻¹ (mod).

UZ:
Har o'rin uchun n=r-l+1 tanlov; raqamlar yig'indisi S=(l+r)·n/2. Har joyda
har raqam n^(k-1) marta. Og'irliklar 1+10+…+10^(k-1)=(10^k-1)/9.
Javob = S · n^(k-1) · (10^k-1) · 9⁻¹ (mod).
"""


class Solution:
    def sumOfNumbers(self, l: int, r: int, k: int) -> int:
        MOD = 10**9 + 7
        cnt = r - l + 1
        digit_sum = (l + r) * cnt // 2
        pow_cnt = pow(cnt, k - 1, MOD)
        pow10 = pow(10, k, MOD)
        geo = (pow10 - 1) * pow(9, MOD - 2, MOD) % MOD
        return digit_sum % MOD * pow_cnt % MOD * geo % MOD
