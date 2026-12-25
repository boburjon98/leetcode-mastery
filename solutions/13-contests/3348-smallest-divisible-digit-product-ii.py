"""
3348. Smallest Divisible Digit Product II
https://leetcode.com/problems/smallest-divisible-digit-product-ii/

Pattern: Factor t into digit primes, then raise the rightmost digit
Time: O(n * D)  Space: O(n)
Return the smallest zero-free integer >= num whose digit product
is divisible by t, or "-1" if none exists. n ≤ 2e5, t ≤ 1e14.
D is the packed digit count, at most a few dozen.

EN:
Digits 1 through 9 use only the primes 2, 3, 5, and 7, so if t
has any other prime factor the answer is "-1". Otherwise count
the required exponents. If num is already zero-free and its
digits cover those exponents, it is the answer. If not, keep the
longest possible prefix of num and raise the next digit by the
smallest amount that still lets the suffix supply the missing
factors. The rightmost feasible raise gives the smallest larger
number of the same length. A suffix is built by packing the
missing factors into digits from 9 down to 2, padding with 1,
and sorting. If no same-length number works, the answer is one
digit longer than num, or long enough for the packed digits,
written in sorted order with leading 1 digits.

UZ:
1 dan 9 gacha raqamlar faqat 2, 3, 5 va 7 tub ko'paytuvchilaridan
foydalanadi, shuning uchun t da boshqa tub ko'paytuvchi bo'lsa
javob "-1". Aks holda kerakli darajalarni sanaymiz. Agar num
allaqachon nolsiz bo'lsa va raqamlari shu darajalarni qoplasa,
javob num ning o'zi. Aks holda num ning imkon qadar uzun
prefiksini saqlaymiz va keyingi raqamni shunday eng kichik
miqdorga oshiramizki, suffiks yetishmayotgan ko'paytuvchilarni
bera olsin. Eng o'ngdagi yaroqli oshirish bir xil uzunlikdagi
eng kichik katta sonni beradi. Suffiks yetishmayotgan
ko'paytuvchilarni 9 dan 2 gacha raqamlarga joylab, 1 bilan
to'ldirib va saralab quriladi. Bir xil uzunlikdagi son topilmasa,
javob num dan bir raqam uzunroq yoki joylangan raqamlar uchun
yetarli uzunlikda bo'ladi va boshida 1 lar bilan saralangan
holda yoziladi.
"""


class Solution:
    def smallestNumber(self, num: str, t: int) -> str:
        need = [0, 0, 0, 0]
        for i, p in enumerate([2, 3, 5, 7]):
            while t % p == 0:
                need[i] += 1
                t //= p
        if t != 1:
            return "-1"

        fact = {
            1: (0, 0, 0, 0),
            2: (1, 0, 0, 0),
            3: (0, 1, 0, 0),
            4: (2, 0, 0, 0),
            5: (0, 0, 1, 0),
            6: (1, 1, 0, 0),
            7: (0, 0, 0, 1),
            8: (3, 0, 0, 0),
            9: (0, 2, 0, 0),
        }

        def pack(req):
            rem = req[:]
            digits = []
            for d in range(9, 1, -1):
                f = fact[d]
                while all(rem[j] >= f[j] for j in range(4)):
                    digits.append(d)
                    for j in range(4):
                        rem[j] -= f[j]
            return digits

        def cover_string(req, length):
            digits = pack(req)
            if len(digits) > length:
                return None
            digits.extend([1] * (length - len(digits)))
            digits.sort()
            return "".join(str(d) for d in digits)

        def remaining(have):
            return [max(0, need[j] - have[j]) for j in range(4)]

        n = len(num)
        pref = [[0, 0, 0, 0]]
        valid = [True]
        for ch in num:
            if ch == "0" or not valid[-1]:
                pref.append(pref[-1][:])
                valid.append(False)
            else:
                f = fact[int(ch)]
                pref.append([pref[-1][j] + f[j] for j in range(4)])
                valid.append(True)

        if valid[n] and all(pref[n][j] >= need[j] for j in range(4)):
            return num

        for i in range(n - 1, -1, -1):
            if not valid[i]:
                continue
            start = 1 if num[i] == "0" else int(num[i]) + 1
            for d in range(start, 10):
                have = [pref[i][j] + fact[d][j] for j in range(4)]
                req = remaining(have)
                suf = cover_string(req, n - i - 1)
                if suf is not None:
                    return num[:i] + str(d) + suf

        digits = pack(need)
        length = max(n + 1, len(digits))
        return cover_string(need, length)
