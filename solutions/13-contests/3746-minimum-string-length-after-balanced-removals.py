"""
3746. Minimum String Length After Balanced Removals
https://leetcode.com/problems/minimum-string-length-after-balanced-removals/

Pattern: Cancel equal counts of the two letters
Time: O(n)  Space: O(1)
Repeatedly delete a substring with equally many 'a' and 'b'.
Return the shortest length that can remain. n ≤ 1e5.

EN:
Every deletion removes the same number of 'a' and 'b', so the
difference between the two counts never changes. That difference
is also a lower bound on the remaining length. It is reachable:
while both letters remain, some adjacent pair is "ab" or "ba",
and deleting that pair shortens the string by two. Repeating
this leaves only the excess copies of the more frequent letter.
The minimum length is therefore the absolute difference of the
two counts.

UZ:
Har bir o'chirish bir xil miqdordagi 'a' va 'b' ni olib tashlaydi,
shuning uchun ikki sanoq farqi o'zgarmaydi. Bu farq qoladigan
uzunlikning ham quyi chegarasi. Unga erishish mumkin: ikkala harf
ham qolgan ekan, qo'shni "ab" yoki "ba" juftligi topiladi va uni
o'chirish satrni ikkiga qisqartiradi. Buni takrorlash faqat
ko'proq uchragan harfning ortiqcha nusxalarini qoldiradi. Eng
kichik uzunlik shuning uchun ikki sanoqning absolut farqidir.
"""


class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        return abs(s.count('a') - s.count('b'))
