"""
2262. Total Appeal of A String
https://leetcode.com/problems/total-appeal-of-a-string/

Pattern: Last occurrence contribution of each character
Time: O(n)  Space: O(1)
The appeal of a substring is its number of distinct characters.
Return the sum of appeal over every substring. n ≤ 1e5.

EN:
Scan the string from left to right and keep the appeal sum of all
substrings that end at the current index. When the character at
index i last appeared at last, that character is new for every
substring that starts after last and ends at i. There are
i - last such substrings, so add that amount to the running sum.
Then add the running sum to the answer and record i as the last
occurrence of the character.

UZ:
Satrni chapdan o'ngga ko'rib, joriy indeksda tugaydigan barcha
qism satrlarning appeal yig'indisini saqlaymiz. i indeksidagi
belgi oxirgi marta last da uchragan bo'lsa, bu belgi last dan
keyin boshlanib i da tugaydigan har bir qism satr uchun yangi.
Bunday qism satrlar soni i - last, shuning uchun shu miqdorni
joriy yig'indiga qo'shamiz. Keyin joriy yig'indini javobga
qo'shamiz va i ni shu belgining oxirgi uchrashi qilib yozamiz.
"""


class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        cur = 0
        ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - 97
            cur += i - last[c]
            ans += cur
            last[c] = i
        return ans
