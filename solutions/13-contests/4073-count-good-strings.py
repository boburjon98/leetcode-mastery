"""
4073. Count Good Strings
https://leetcode.com/problems/count-good-strings/

Pattern: Matrix expo Fibonacci
Time: O(log n)  Space: O(1)
Good a/b strings of length n ≡ 2 · F_n (mod 10^9+7). n ≤ 10^15.

EN:
    Closed form / recurrence collapses to Fibonacci: answer = 2·F_n.
    Raise [[1,1],[1,0]]^n; entry [0][1] is F_n (F_0=0, F_1=1).

UZ:
Yopiq formula Fibonacci ga tushadi: javob = 2·F_n. [[1,1],[1,0]]^n;
[0][1] elementi F_n (F_0=0, F_1=1).
"""

MOD = 10**9 + 7


def mat_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [
            (a[0][0] * b[0][0] + a[0][1] * b[1][0]) % MOD,
            (a[0][0] * b[0][1] + a[0][1] * b[1][1]) % MOD,
        ],
        [
            (a[1][0] * b[0][0] + a[1][1] * b[1][0]) % MOD,
            (a[1][0] * b[0][1] + a[1][1] * b[1][1]) % MOD,
        ],
    ]


def mat_pow(p: int) -> list[list[int]]:
    r = [[1, 0], [0, 1]]
    b = [[1, 1], [1, 0]]
    while p:
        if p & 1:
            r = mat_mul(r, b)
        b = mat_mul(b, b)
        p >>= 1
    return r


class Solution:
    def countGoodStrings(self, n: int) -> int:
        return 2 * mat_pow(n)[0][1] % MOD
