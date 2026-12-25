"""
3871. Count Commas in Range II
https://leetcode.com/problems/count-commas-in-range-ii/

Pattern: Group integers by digit length
Time: O(log n)  Space: O(1)
Count commas used when writing every integer from 1 through n with
thousands separators. n can be as large as 1e15, so the range is
counted by digit length.

EN:
A number with d digits uses (d - 1) // 3 commas. Walk digit lengths
from 1 upward. For each length, the block runs from the first
d-digit number through min(n, the last d-digit number). If that
length uses any commas, add the block size times the commas per
number. Numbers with at most three digits add nothing.

UZ:
d xonali son (d - 1) // 3 ta vergul ishlatadi. Xona uzunliklarini
1 dan yuqoriga yuramiz. Har uzunlik uchun blok birinchi d xonali
sondan min(n, oxirgi d xonali son) gacha boradi. Shu uzunlik vergul
ishlatsa, blok hajmini har sondagi vergullar soniga ko'paytirib
qo'shamiz. Ko'pi bilan uch xonali sonlar hech narsa qo'shmaydi.
"""


class Solution:
    def countCommas(self, n: int) -> int:
        # numbers with d digits use (d-1)//3 commas
        ans = 0
        start = 1
        digits = 1
        while start <= n:
            end = min(n, start * 10 - 1)
            commas = (digits - 1) // 3
            if commas:
                ans += (end - start + 1) * commas
            start *= 10
            digits += 1
        return ans
