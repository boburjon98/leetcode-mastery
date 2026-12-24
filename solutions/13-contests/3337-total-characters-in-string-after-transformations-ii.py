"""
3337. Total Characters in String After Transformations II
https://leetcode.com/problems/total-characters-in-string-after-transformations-ii/

Pattern: Matrix exponentiation of the 26 letter transitions
Time: O(26^3 log t + n)  Space: O(26^2)
Each letter expands into the next nums[letter] letters, wrapping
past z. Return the length after t transforms, modulo 1e9+7.
n ≤ 1e5, t ≤ 1e9.

EN:
Only the length matters, so track how many copies of each letter
exist. One transformation sends a letter to a fixed multiset of
following letters. That map is a 26 by 26 matrix. Raising the
matrix to power t and applying it to the starting counts gives
the counts after t transformations. The answer is the sum of
those counts. Matrix exponentiation keeps t up to 1e9 cheap.

UZ:
Faqat uzunlik muhim, shuning uchun har bir harfning nechta
nusxasi borligini yuritamiz. Bitta almashtirish harfni keyingi
harflarning belgilangan to'plamiga yuboradi. Bu xarita 26 ga 26
matritsa. Matritsani t darajaga ko'tarib boshlang'ich sanoqlarga
qo'llash t almashtirishdan keyingi sanoqlarni beradi. Javob shu
sanoqlar yig'indisi. Matritsa darajasi t ni 1e9 gacha arzon
qiladi.
"""

from typing import List


class Solution:
    def lengthAfterTransformations(self, s: str, t: int, nums: List[int]) -> int:
        MOD = 10**9 + 7

        def mul(a, b):
            n = 26
            c = [[0] * n for _ in range(n)]
            for i in range(n):
                for k in range(n):
                    if a[i][k] == 0:
                        continue
                    aik = a[i][k]
                    for j in range(n):
                        c[i][j] = (c[i][j] + aik * b[k][j]) % MOD
            return c

        trans = [[0] * 26 for _ in range(26)]
        for i in range(26):
            for step in range(1, nums[i] + 1):
                trans[i][(i + step) % 26] += 1

        # raise trans to power t
        base = trans
        result = [[1 if i == j else 0 for j in range(26)] for i in range(26)]
        exp = t
        while exp:
            if exp & 1:
                result = mul(result, base)
            base = mul(base, base)
            exp >>= 1

        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        ans = 0
        for i in range(26):
            if cnt[i] == 0:
                continue
            produced = 0
            for j in range(26):
                produced = (produced + result[i][j]) % MOD
            ans = (ans + cnt[i] * produced) % MOD
        return ans
