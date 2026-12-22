"""
3448. Count Substrings Divisible By Last Digit
https://leetcode.com/problems/count-substrings-divisible-by-last-digit/

Pattern: Running remainder counts for each possible last digit
Time: O(n)  Space: O(1)
Count substrings whose integer value is divisible by their
non-zero last digit. Leading zeros are allowed. |s| ≤ 1e5.

EN:
Walk the string and, for every modulus from 2 through 9 except
5, keep how many substrings ending at the previous character
have each remainder. Extending those substrings by the new
digit updates the remainders, and the new single digit is
added as well. A substring ending in 0 is never counted. A
substring ending in 1, 2, or 5 is always divisible by that
last digit, so every substring ending there counts. For any
other last digit, the answer adds the number of substrings
ending here whose value is 0 modulo that digit.

UZ:
Satr bo'ylab yuramiz va 5 dan tashqari 2 dan 9 gacha har bir
modul uchun oldingi belgida tugaydigan qism satrlarning har
bir qoldiq bo'yicha sonini saqlaymiz. Ularni yangi raqam bilan
uzaytirish qoldiqlarni yangilaydi, yangi bitta raqam ham
qo'shiladi. 0 bilan tugaydigan qism satr hech qachon
sanalmaydi. 1, 2 yoki 5 bilan tugaydigan qism satr shu oxirgi
raqamga doim bo'linadi, shuning uchun u yerda tugaydigan har
bir qism satr hisoblanadi. Boshqa oxirgi raqam uchun javobga
shu yerda tugaydigan va qiymati shu raqamga bo'linganda
qoldig'i 0 bo'lgan qism satrlar soni qo'shiladi.
"""


class Solution:
    def countSubstrings(self, s: str) -> int:
        mods = (2, 3, 4, 6, 7, 8, 9)
        freq = {m: [0] * m for m in mods}
        ans = 0
        ends = 0
        for ch in s:
            d = ord(ch) - 48
            ends += 1
            for m in mods:
                nf = [0] * m
                nf[d % m] += 1
                prev = freq[m]
                for r in range(m):
                    c = prev[r]
                    if c:
                        nf[(r * 10 + d) % m] += c
                freq[m] = nf
            if d == 0:
                continue
            if d in (1, 2, 5):
                ans += ends
            else:
                ans += freq[d][0]
        return ans
