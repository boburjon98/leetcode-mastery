"""
3614. Process String with Special Operations II
https://leetcode.com/problems/process-string-with-special-operations-ii/

Pattern: Track lengths forward, then walk the index backward
Time: O(n)  Space: O(n)
Letters append, '*' deletes the last character, '#' duplicates the
current string, and '%' reverses it. Return the k-th character of
the final string, or '.' if k is out of range. The final length can
reach 1e15, so the string itself cannot be built.

EN:
First scan left to right and store only the length after each
character. If k is at least the final length, return '.'. Then scan
right to left and undo each operation while moving k back to the
position it came from. A deletion does not move k. A duplication
maps an index in the second half back by one half. A reversal
mirrors k inside the current length. A letter is the answer when k
points at the last position; otherwise that letter is dropped and
the search continues.

UZ:
Avval chapdan o'ngga yurib, har bir belgidan keyingi uzunliknigina
saqlaymiz. Agar k yakuniy uzunlikdan kam bo'lmasa, '.' qaytaramiz.
Keyin o'ngdan chapga yurib, har bir amalni bekor qilamiz va k ni u
kelgan pozitsiyaga qaytaramiz. O'chirish k ni siljitmaydi. Nusxalash
ikkinchi yarmdagi indeksni bir yarimga orqaga ko'chiradi. Teskari
qilish k ni joriy uzunlik ichida aks ettiradi. Harf, k oxirgi
pozitsiyani ko'rsatsa, javob bo'ladi; aks holda shu harf tashlanadi
va qidiruv davom etadi.
"""


class Solution:
    def processStr(self, s: str, k: int) -> str:
        lens = [0] * len(s)
        cur = 0
        for i, ch in enumerate(s):
            if ch == "*":
                if cur:
                    cur -= 1
            elif ch == "#":
                cur *= 2
            elif ch == "%":
                pass
            else:
                cur += 1
            lens[i] = cur
        if k >= cur:
            return "."
        for i in range(len(s) - 1, -1, -1):
            ch = s[i]
            after = lens[i]
            before = lens[i - 1] if i else 0
            if ch == "*":
                cur = before
            elif ch == "#":
                half = before
                if half and k >= half:
                    k -= half
                cur = half
            elif ch == "%":
                k = after - 1 - k
                cur = after
            else:
                if k == after - 1:
                    return ch
                cur = before
        return "."
