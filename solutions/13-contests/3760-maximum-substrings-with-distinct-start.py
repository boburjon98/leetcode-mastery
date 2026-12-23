"""
3760. Maximum Substrings With Distinct Start
https://leetcode.com/problems/maximum-substrings-with-distinct-start/

Pattern: One substring start per distinct character
Time: O(n)  Space: O(1)
Split s into as many substrings as possible so that no two
substrings start with the same character. n ≤ 1e5.

EN:
Each character can start at most one substring, so the answer
cannot exceed the number of distinct characters. That bound is
reachable: start a new substring at the first occurrence of each
character, and attach every later repeat to the current
substring. The number of pieces is therefore the number of
distinct characters in s.

UZ:
Har bir belgi ko'pi bilan bitta qism satrni boshlashi mumkin,
shuning uchun javob turli belgilar sonidan oshmaydi. Bu chegara
erishiladi: har bir belgining birinchi uchrashida yangi qism
satr boshlaymiz va keyingi takrorlarni joriy qism satrga
qo'shamiz. Shuning uchun bo'laklar soni s dagi turli belgilar
soniga teng.
"""


class Solution:
    def maxDistinct(self, s: str) -> int:
        return len(set(s))
