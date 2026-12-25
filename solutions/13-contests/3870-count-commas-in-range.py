"""
3870. Count Commas in Range
https://leetcode.com/problems/count-commas-in-range/

Pattern: Closed form for one comma per number from 1000 to n
Time: O(1)  Space: O(1)
Count commas used when writing every integer from 1 to n in
standard formatting. n ≤ 1e5, so each qualifying number uses
exactly one comma.

EN:
Numbers below 1000 use no commas. From 1000 through n, and n is
at most 100000, every number uses exactly one comma. The count
is therefore n - 999 when n is at least 1000, and 0 otherwise.

UZ:
1000 dan kichik sonlarda vergul yo'q. 1000 dan n gacha, n esa
ko'pi bilan 100000, har bir son aynan bitta vergul ishlatadi.
Shuning uchun n kamida 1000 bo'lsa javob n - 999, aks holda 0.
"""


class Solution:
    def countCommas(self, n: int) -> int:
        return 0 if n < 1000 else n - 999
