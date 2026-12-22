"""
3849. Maximum Bitwise XOR After Rearrangement
https://leetcode.com/problems/maximum-bitwise-xor-after-rearrangement/

Pattern: Greedy bit placement from the most significant bit
Time: O(n)  Space: O(n)
Rearrange binary string t and XOR it with the fixed string
s. Return the XOR string with the largest integer value.
n ≤ 2e5, so trying every rearrangement is impossible.

EN:
The largest XOR value is the one whose bits form the
largest binary string, so decide the result from left to
right. At each position, place a 1 whenever a remaining bit
of t can differ from s. If s is 0, spend a remaining 1 when
one exists; if s is 1, spend a remaining 0 when one exists.
Otherwise the bit is forced to 0. This greedy choice makes
the earliest possible bits equal to 1.

UZ:
Eng katta XOR qiymati bitlari eng katta ikkilik satrni
hosil qiladigan qiymatdir, shuning uchun natijani chapdan
o'ngga qaror qilamiz. Har bir pozitsiyada t ning qolgan
biti s dan farq qila olsa, 1 qo'yamiz. Agar s 0 bo'lsa va
qolgan 1 bo'lsa, uni sarflaymiz; agar s 1 bo'lsa va qolgan
0 bo'lsa, uni sarflaymiz. Aks holda bit 0 bo'lishga
majbur. Bu ochko'z tanlov eng erta mumkin bo'lgan bitlarni
1 qiladi.
"""


class Solution:
    def maximumXor(self, s: str, t: str) -> str:
        ones = t.count("1")
        zeros = len(t) - ones
        out = []
        for ch in s:
            if ch == "0":
                if ones:
                    out.append("1")
                    ones -= 1
                else:
                    out.append("0")
                    zeros -= 1
            else:
                if zeros:
                    out.append("1")
                    zeros -= 1
                else:
                    out.append("0")
                    ones -= 1
        return "".join(out)
