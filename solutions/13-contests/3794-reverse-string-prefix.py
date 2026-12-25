"""
3794. Reverse String Prefix
https://leetcode.com/problems/reverse-string-prefix/

Pattern: Reverse the first k characters and keep the rest
Time: O(n)  Space: O(n)
Return the string after reversing a prefix of length k.
n ≤ 100, 1 ≤ k ≤ n.

EN:
The first k characters must be written backwards, and every
character after position k stays where it is. Slicing gives
that prefix, reversing the slice writes it backwards, and
joining it with the untouched suffix builds the answer.
When k is 1 the prefix is a single character, so the string
does not change.

UZ:
Birinchi k ta belgi teskari yozilishi kerak, k dan keyingi
har bir belgi esa joyida qoladi. Kesish shu prefiksni beradi,
kesimni teskari qilish uni orqaga yozadi, va uni o'zgarmagan
suffiks bilan birlashtirish javobni quradi. k 1 bo'lsa
prefiks bitta belgi, shuning uchun satr o'zgarmaydi.
"""


class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        return s[:k][::-1] + s[k:]
