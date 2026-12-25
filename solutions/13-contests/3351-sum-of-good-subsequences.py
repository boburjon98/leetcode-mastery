"""
3351. Sum of Good Subsequences
https://leetcode.com/problems/sum-of-good-subsequences/

Pattern: Count and sum good subsequences by their ending value
Time: O(n)  Space: O(A)
Sum every subsequence whose consecutive values differ by exactly
1, including length-1 subsequences. Answer modulo 1e9+7.
n ≤ 1e5, nums[i] ≤ 1e5.

EN:
Scan left to right and keep, for each value, how many good
subsequences currently end with that value and what those
subsequences sum to. The current value x can stand alone, or it
can be appended to a good subsequence that ends at x-1 or x+1.
Appending x adds x once for every such subsequence, so the new
sum is the old sum plus that count times x. Add these new
subsequences into the buckets for x. Every good subsequence ends
at some value, so the answer is the sum of all stored sums.

UZ:
Chapdan o'ngga yuramiz va har bir qiymat uchun hozir shu qiymat
bilan tugaydigan yaxshi ketma-ketliklar sonini va ularning
yig'indisini saqlaymiz. Joriy qiymat x yolg'iz turishi yoki
x-1 yoxud x+1 bilan tugaydigan yaxshi ketma-ketlikka
qo'shilishi mumkin. x ni qo'shish har bir shunday ketma-ketlik
uchun x ni bir marta qo'shadi, shuning uchun yangi yig'indi eski
yig'indi va shu sanoqning x ga ko'paytmasidir. Yangi
ketma-ketliklarni x chelaklariga qo'shamiz. Har bir yaxshi
ketma-ketlik biror qiymatda tugaydi, shuning uchun javob barcha
saqlangan yig'indilarning yig'indisidir.
"""

from typing import List


class Solution:
    def sumOfGoodSubsequences(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        MAXV = 100000
        cnt = [0] * (MAXV + 2)
        sm = [0] * (MAXV + 2)
        for x in nums:
            add_cnt = 1
            add_sm = x
            if x - 1 >= 0:
                add_cnt += cnt[x - 1]
                add_sm += sm[x - 1] + cnt[x - 1] * x
            if x + 1 <= MAXV:
                add_cnt += cnt[x + 1]
                add_sm += sm[x + 1] + cnt[x + 1] * x
            cnt[x] = (cnt[x] + add_cnt) % MOD
            sm[x] = (sm[x] + add_sm) % MOD
        return sum(sm) % MOD
