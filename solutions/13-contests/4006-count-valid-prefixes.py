"""
4006. Count Valid Prefixes
https://leetcode.com/problems/count-valid-prefixes/

Pattern: Prefix balance of zeros and ones
Time: O(n)  Space: O(1)
Count prefixes that can be rearranged into an alternating
01/10 string. n ≤ 100.

EN:
A rearrangeable alternating string of length L can use at most
ceil(L / 2) zeros and at most ceil(L / 2) ones. Scan the string
once, keep running counts of both characters, and accept a
prefix when the larger count stays within (L + 1) // 2.

UZ:
L uzunlikdagi qayta tartiblanadigan muqobil satrda ko'pi bilan
ceil(L / 2) ta nol va ko'pi bilan ceil(L / 2) ta bir bo'lishi
mumkin. Satrni bir marta skan qilib, ikkala belgining joriy
sonini saqlaymiz va katta son (L + 1) // 2 ichida qolsa
prefiksni qabul qilamiz.
"""


class Solution:
    def countValidPrefixes(self, s: str) -> int:
        c0 = c1 = 0
        ans = 0
        for i, ch in enumerate(s):
            if ch == "0":
                c0 += 1
            else:
                c1 += 1
            L = i + 1
            if max(c0, c1) <= (L + 1) // 2:
                ans += 1
        return ans
