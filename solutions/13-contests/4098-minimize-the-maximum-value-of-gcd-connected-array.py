"""
4098. Minimize the Maximum Value of GCD-Connected Array
https://leetcode.com/problems/minimize-the-maximum-value-of-gcd-connected-array/

Pattern: Number theory + closed-form greedy
Time: O(sqrt(value))  Space: O(1)
n, value up to 1e9 — cannot build the array.

EN:
Strictly increasing positives with gcd(adj) > 1 and nums[index] = value.
gcd > 1 ⇒ adjacent differ by ≥ 2; neighbors of `value` must share a factor,
so differ by ≥ p = smallest prime factor of value. value ± p is always even,
so afterward steps of 2 (stay even, gcd ≥ 2) are optimal. Left: place
value−p, then −2 each step; if nums[0] would be ≤ 0, impossible (also
value=1 never works). Right: if index is last return value; else
value + p + 2*(n-2-index).

UZ:
Qat'iy o'suvchi musbat, gcd(qo'shni)>1, nums[index]=value. gcd>1 ⇒ farq ≥2;
value qo'shnilari umumiy bo'luvchiga ega → farq ≥ p (eng kichik tub
bo'luvchi). value±p har doim juft → keyin +2/-2 (juft qoladi) optimal.
Chap: value−p, keyin −2; nums[0]≤0 bo'lsa imkonsiz (value=1 ham).
O'ng: index oxirgi bo'lsa value; aks holda value+p+2*(n-2-index).
"""

from math import isqrt


class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        if value == 1:
            return -1
        p = value
        for x in range(2, isqrt(value) + 1):
            if value % x == 0:
                p = x
                break
        if value - p - (index - 1) * 2 <= 0:
            return -1
        if index == n - 1:
            return value
        return value + p + (n - 2 - index) * 2
