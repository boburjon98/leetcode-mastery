"""
3343. Count Number of Balanced Permutations
https://leetcode.com/problems/count-number-of-balanced-permutations/

Pattern: Digit DP over even slots and even-index sum
Time: O(10 * n * S * F)  Space: O(n * S)
Count distinct permutations whose even-index digits and
odd-index digits have the same sum. Answer modulo 1e9+7.
n ≤ 80, S ≤ 360, F ≤ 80.

EN:
A balanced permutation needs an even digit sum, otherwise the
two index groups cannot match. Put half of the sum on the even
indices. There are ceil(n/2) even indices and floor(n/2) odd
indices. Process digits from 0 to 9. For each digit, try every
count that can go to the even indices; the rest go to the odd
indices. Choosing positions for those copies multiplies the
ways by the two binomial coefficients. After every digit is
placed, the states that used every even index and exactly half
the sum are the balanced permutations. Identical digits are
already handled by choosing positions, so each distinct
permutation is counted once.

UZ:
Muvozanatli o'rin almashtirish uchun raqamlar yig'indisi juft
bo'lishi kerak, aks holda ikki indeks guruhi tenglasha olmaydi.
Yig'indining yarmini juft indekslarga qo'yamiz. Juft indekslar
ceil(n/2) ta, toq indekslar floor(n/2) ta. Raqamlarni 0 dan 9
gacha ko'rib chiqamiz. Har bir raqam uchun juft indekslarga
ketishi mumkin bo'lgan har bir sonni sinaymiz; qolgani toq
indekslarga ketadi. Bu nusxalar uchun o'rin tanlash usullar
sonini ikki binomial koeffitsientga ko'paytiradi. Barcha
raqamlar joylangach, barcha juft indekslarni ishlatgan va
yig'indining yarmini olgan holatlar muvozanatli o'rin
almashtirishlardir. Bir xil raqamlar o'rin tanlash orqali
hisobga olingan, shuning uchun har bir turli o'rin almashtirish
bir marta sanaladi.
"""


class Solution:
    def countBalancedPermutations(self, num: str) -> int:
        velunexorai = num
        MOD = 10**9 + 7
        freq = [0] * 10
        total = 0
        for ch in velunexorai:
            d = ord(ch) - 48
            freq[d] += 1
            total += d
        if total % 2:
            return 0

        n = len(velunexorai)
        even = (n + 1) // 2
        odd = n // 2
        half = total // 2

        comb = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            comb[i][0] = 1
            for j in range(1, i + 1):
                comb[i][j] = (comb[i - 1][j - 1] + comb[i - 1][j]) % MOD

        # dp[used_even][even_sum]
        dp = [[0] * (half + 1) for _ in range(even + 1)]
        dp[0][0] = 1
        placed = 0
        for d in range(10):
            f = freq[d]
            ndp = [[0] * (half + 1) for _ in range(even + 1)]
            for used in range(even + 1):
                odd_used = placed - used
                even_left = even - used
                odd_left = odd - odd_used
                for s in range(half + 1):
                    cur = dp[used][s]
                    if not cur:
                        continue
                    max_take = min(f, even_left)
                    for take in range(max_take + 1):
                        rest = f - take
                        if rest > odd_left:
                            continue
                        ns = s + take * d
                        if ns > half:
                            break
                        ways = cur * comb[even_left][take] % MOD * comb[odd_left][rest] % MOD
                        ndp[used + take][ns] = (ndp[used + take][ns] + ways) % MOD
            dp = ndp
            placed += f
        return dp[even][half]
