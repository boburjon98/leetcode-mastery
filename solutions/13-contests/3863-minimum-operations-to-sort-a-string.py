"""
3863. Minimum Operations to Sort a String
https://leetcode.com/problems/minimum-operations-to-sort-a-string/

Pattern: Endpoint case split for proper substring sorts
Time: O(n)  Space: O(1)
Sort a string by sorting proper substrings. The answer is always
0, 1, 2, 3, or -1. n ≤ 1e5.

EN:
If the string is already sorted, the answer is 0. A length-2
unsorted string cannot change, because every proper substring is a
single letter, so the answer is -1. Let mn and mx be the smallest
and largest letters. If mn is already first or mx is already last,
sorting the rest of the string finishes in one operation. If mx is
first, mn is last, and each of them appears once, those two letters
are stuck at the wrong ends and three operations are required.
Otherwise a smallest or largest letter sits in the middle, one
operation can move it to an end, and a second operation sorts the
rest, so the answer is 2.

UZ:
Satr allaqachon saralangan bo'lsa, javob 0. Uzunligi 2 bo'lgan
saralanmagan satr o'zgara olmaydi, chunki har bir haqiqiy qism satr
bitta harf, shuning uchun javob -1. mn va mx eng kichik va eng katta
harflar bo'lsin. mn allaqachon birinchi yoki mx allaqachon oxirgi
bo'lsa, qolgan satrni saralash bir amalda tugaydi. mx birinchi, mn
oxirgi va ularning har biri bir marta uchrasa, bu ikki harf noto'g'ri
uchlarda qotib qoladi va uch amal kerak. Aks holda eng kichik yoki
eng katta harf o'rtada turadi, bir amal uni uchga siljitadi va
ikkinchi amal qolganini saralaydi, shuning uchun javob 2.
"""


class Solution:
    def minOperations(self, s: str) -> int:
        if s == ''.join(sorted(s)):
            return 0
        if len(s) <= 2:
            return -1
        mn = min(s)
        mx = max(s)
        if s[0] == mn or s[-1] == mx:
            return 1
        if s[0] == mx and s[-1] == mn and s.count(mx) == 1 and s.count(mn) == 1:
            return 3
        return 2
