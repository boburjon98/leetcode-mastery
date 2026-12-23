"""
4106. Find Mismatched Segments Between Two Strings
https://leetcode.com/problems/find-mismatched-segments-between-two-strings/

Pattern: Scan and collect each maximal mismatch run
Time: O(n)  Space: O(n)
Return the substrings of every maximal contiguous range where
the two strings differ at every index, in left-to-right order.
1 ≤ n ≤ 100.

EN:
Walk both strings from left to right. Equal characters are
skipped, because they cannot belong to a mismatched segment.
When two characters differ, keep moving right while every
position still differs. That run is one maximal segment, so
append the two substrings covering it and continue from the
next index. The segments come out in increasing start order.

UZ:
Ikkala satrni chapdan o'ngga yuramiz. Teng harflar o'tkazib
yuboriladi, chunki ular mos kelmagan segmentga kira olmaydi.
Ikki harf farq qilsa, har bir pozitsiya hali ham farq qilar
ekan, o'ngga yurishda davom etamiz. Bu yurish bitta maksimal
segment, shuning uchun uni qoplaydigan ikki qism satrni
qo'shamiz va keyingi indeksdan davom etamiz. Segmentlar
boshlanish indeksi o'sish tartibida chiqadi.
"""


class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        n = len(s1)
        ans = []
        i = 0
        while i < n:
            if s1[i] == s2[i]:
                i += 1
            else:
                j = i
                while j < n and s1[j] != s2[j]:
                    j += 1
                ans.append([s1[i:j], s2[i:j]])
                i = j
        return ans
