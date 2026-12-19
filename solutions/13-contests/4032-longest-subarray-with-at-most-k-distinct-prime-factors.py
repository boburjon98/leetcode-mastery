"""
4032. Longest Subarray With at Most K Distinct Prime Factors
https://leetcode.com/problems/longest-subarray-with-at-most-k-distinct-prime-factors/

Pattern: Sliding window over the union of prime factors
Time: O(mx log log mx + n · ω)  Space: O(mx + n)
Longest subarray whose elements together use at most k distinct primes.
n ≤ 1e5 and nums[i] ≤ 1e5, so factor every value after a smallest-prime
sieve, then keep a window.

EN:
Build the smallest prime factor of every value up to the array maximum.
Factor each number into its distinct primes. Expand a right pointer and
count how many window elements contain each prime. When the number of
primes with a positive count exceeds k, drop elements from the left
until the window is valid again. The longest valid window is the answer.
If even a single element has more than k primes, that length stays 0
until a valid window appears, and the function returns 0 when none does.

UZ:
Massiv maksimumigacha har qiymatning eng kichik tub bo'luvchisini
quramiz. Har sonni uning turli tublariga ajratamiz. O'ng ko'rsatkichni
kengaytirib, oynadagi elementlar har tubni necha marta o'z ichiga
olishini sanaymiz. Musbat sanoqli tublar soni k dan oshsa, oyna yana
yaroqli bo'lguncha chapdan elementlarni olib tashlaymiz. Eng uzun
yaroqli oyna javob. Hatto bitta elementda k dan ko'p tub bo'lsa, yaroqli
oyna chiqmaguncha uzunlik 0 qoladi va hech biri chiqmasa 0 qaytadi.
"""


class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        mx = max(nums)
        spf = list(range(mx + 1))
        r = int(mx ** 0.5)
        for i in range(2, r + 1):
            if spf[i] == i:
                for j in range(i * i, mx + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def factors(x):
            res = []
            while x > 1:
                p = spf[x]
                res.append(p)
                while x % p == 0:
                    x //= p
            return res

        facs = [factors(x) for x in nums]
        cnt = {}
        distinct = 0
        left = 0
        best = 0
        for right, fs in enumerate(facs):
            for p in fs:
                if cnt.get(p, 0) == 0:
                    distinct += 1
                cnt[p] = cnt.get(p, 0) + 1
            while distinct > k:
                for p in facs[left]:
                    cnt[p] -= 1
                    if cnt[p] == 0:
                        distinct -= 1
                left += 1
            length = right - left + 1
            if length > best:
                best = length
        return best
