"""
3756. Concatenate Non-Zero Digits and Multiply by Sum II
https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/

Pattern: Prefix counts and concatenated nonzero values
Time: O(n + q)  Space: O(n)
For each query substring, concatenate the nonzero digits into
x, then return x times the digit sum of x, modulo 1e9+7.
n, q ≤ 1e5.

EN:
Scan the string once and collect the nonzero digits in order.
Prefix arrays record how many nonzero digits and what digit
sum appear up to each position. A second prefix stores the
concatenated value of those nonzero digits, modulo 1e9+7,
together with powers of 10. For a query, the number of nonzero
digits in the range gives the slice of that concatenation.
Subtract the prefix value before the slice after shifting it
by the slice length, then multiply by the range digit sum.

UZ:
Satrni bir marta ko'rib, noldan farqli raqamlarni tartib bilan
yig'amiz. Prefiks massivlar har bir pozitsiyagacha nechta
noldan farqli raqam va ularning yig'indisi borligini saqlaydi.
Ikkinchi prefiks shu raqamlarning 1e9+7 modulidagi
birlashtirilgan qiymatini va 10 ning darajalarini saqlaydi.
So'rov uchun oraliqdagi noldan farqli raqamlar soni shu
birlashmaning kesimini beradi. Kesimdan oldingi prefiks
qiymatini kesim uzunligiga siljitib ayiramiz, so'ng oraliq
raqamlar yig'indisiga ko'paytiramiz.
"""

from typing import List


class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        m = len(s)
        cnt = [0] * (m + 1)
        dsum = [0] * (m + 1)
        digits = []
        for i, ch in enumerate(s):
            d = ord(ch) - 48
            cnt[i + 1] = cnt[i]
            dsum[i + 1] = dsum[i]
            if d:
                cnt[i + 1] += 1
                dsum[i + 1] += d
                digits.append(d)
        val = [0] * (len(digits) + 1)
        for i, d in enumerate(digits):
            val[i + 1] = (val[i] * 10 + d) % MOD
        pow10 = [1] * (len(digits) + 1)
        for i in range(1, len(pow10)):
            pow10[i] = pow10[i - 1] * 10 % MOD

        ans = []
        for l, r in queries:
            length = cnt[r + 1] - cnt[l]
            if length == 0:
                ans.append(0)
                continue
            left = cnt[l]
            x = (val[left + length] - val[left] * pow10[length]) % MOD
            sm = dsum[r + 1] - dsum[l]
            ans.append(x * sm % MOD)
        return ans
