"""
3389. Minimum Operations to Make Character Frequencies Equal
https://leetcode.com/problems/minimum-operations-to-make-character-frequencies-equal/

Pattern: Enumerate the common frequency, then DP over the alphabet
Time: O(26 * n)  Space: O(26)
Delete, insert, or change a letter to the next alphabet letter
until every letter that still occurs appears the same number of times.
3 ≤ n ≤ 2·10^4. A letter cannot change from z to a.

EN:
Count each letter and keep n as an upper bound, because deleting
every character makes the empty string good. Enumerate the shared
frequency y from 1 to the largest count. For each letter, the final
frequency is either 0 or y. Deleting or inserting can reach either
choice. Changing a letter into the next one is useful only when the
next letter is still below y: each such change replaces one deletion
and one insertion. Track the cheapest cost when the previous letter
is removed and when it is kept, because those two cases free a
different number of characters that can be changed forward. The
answer is the minimum over every y and over deleting the whole string.

UZ:
Har bir harfni sanaymiz va n ni yuqori chegara qilib saqlaymiz,
chunki barcha belgilarni o'chirish bo'sh satrni yaxshi qiladi.
Umumiy chastota y ni 1 dan eng katta sanoqgacha sanab chiqamiz.
Har bir harfning yakuniy chastotasi 0 yoki y bo'ladi. O'chirish
yoki qo'shish ikkala tanlovga ham yetadi. Harfni keyingisiga
o'zgartirish faqat keyingi harf hali y dan kam bo'lsa foydali:
har bir shunday o'zgartirish bitta o'chirish va bitta qo'shish
o'rnini bosadi. Oldingi harf olib tashlangan va saqlangan
holatlarning eng arzon narxini alohida yuritamiz, chunki bu ikki
holat oldinga o'zgartirish mumkin bo'lgan belgilar sonini turlicha
qoldiradi. Javob har bir y va butun satrni o'chirish orasidagi
minimumdir.
"""


class Solution:
    def makeStringGood(self, s: str) -> int:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        n = len(s)
        ans = n
        for y in range(1, max(cnt) + 1):
            drop = [0] * 26
            keep = [0] * 26
            drop[0] = cnt[0]
            keep[0] = abs(cnt[0] - y)
            for i in range(1, 26):
                drop[i] = min(drop[i - 1], keep[i - 1]) + cnt[i]
                best = min(drop[i - 1], keep[i - 1]) + abs(cnt[i] - y)
                if cnt[i] < y:
                    need = y - cnt[i]
                    best = min(best, drop[i - 1] + need - min(need, cnt[i - 1]))
                    best = min(
                        best,
                        keep[i - 1] + need - min(need, max(0, cnt[i - 1] - y)),
                    )
                keep[i] = best
            ans = min(ans, drop[25], keep[25])
        return ans
