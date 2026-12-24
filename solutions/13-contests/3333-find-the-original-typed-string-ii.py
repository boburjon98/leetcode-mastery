"""
3333. Find the Original Typed String II
https://leetcode.com/problems/find-the-original-typed-string-ii/

Pattern: Count run choices, subtract originals shorter than k
Time: O(m * k)  Space: O(k)
word is the typed output after possible long presses. Count
original strings of length at least k, modulo 1e9+7.
n ≤ 5e5, k ≤ 2000, m is the number of runs.

EN:
Each run of equal characters came from between 1 and its length
presses of that character. The total number of originals is the
product of the run lengths. If there are already at least k
runs, every original has length at least k, so that product is
the answer. Otherwise only originals shorter than k must be
subtracted. Those short originals use fewer than k runs, so a
knapsack over the runs and lengths below k is small enough.

UZ:
Bir xil belgilardan iborat har bir qator shu belgining 1 tadan
qator uzunligigacha bosilishidan kelgan. Barcha asl satrlar soni
qator uzunliklarining ko'paytmasi. Qatorlar soni allaqachon
kamida k bo'lsa, har bir asl satr uzunligi kamida k, shuning
uchun javob shu ko'paytma. Aks holda faqat k dan qisqa asl
satrlarni ayirish kerak. Bunday qisqa satrlar k dan kam qator
ishlatadi, shuning uchun qatorlar va k dan kichik uzunliklar
ustidagi ryukzak yetarlicha kichik.
"""


class Solution:
    def possibleStringCount(self, word: str, k: int) -> int:
        MOD = 10**9 + 7
        groups = []
        cnt = 1
        for i in range(1, len(word)):
            if word[i] == word[i - 1]:
                cnt += 1
            else:
                groups.append(cnt)
                cnt = 1
        groups.append(cnt)

        total = 1
        for g in groups:
            total = total * g % MOD
        if len(groups) >= k:
            return total

        dp = [0] * k
        dp[0] = 1
        for g in groups:
            pref = [0] * (k + 1)
            for s in range(k):
                pref[s + 1] = (pref[s] + dp[s]) % MOD
            ndp = [0] * k
            for s in range(1, k):
                lo = max(0, s - g)
                ndp[s] = (pref[s] - pref[lo]) % MOD
            dp = ndp
        less = sum(dp) % MOD
        return (total - less) % MOD
