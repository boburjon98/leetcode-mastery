"""
3889. Mirror Frequency Distance
https://leetcode.com/problems/mirror-frequency-distance/

Pattern: Pair each character with its alphabet or digit mirror
Time: O(n)  Space: O(1)
Letters mirror across a..z and digits mirror across 0..9. For each
distinct mirror pair, add the absolute frequency difference. Each
pair is counted once. n ≤ 5e5.

EN:
Count every character. For a character not yet counted, find its
mirror: digits map by 9 minus the digit, and letters map by z minus
the offset from a. Mark both characters as seen and add the absolute
difference of their frequencies. A missing mirror contributes its
partner's full frequency.

UZ:
Har bir belgini sanaymiz. Hali sanalmagan belgi uchun uning
ko'zgusini topamiz: raqamlar 9 dan raqamni ayirish bilan, harflar
esa a dan siljishni z dan ayirish bilan aks etadi. Ikkala belgini
ko'rilgan deb belgilaymiz va chastotalarining absolut farqini
qo'shamiz. Yo'q ko'zgu o'z juftining to'liq chastotasini qo'shadi.
"""


class Solution:
    def mirrorFrequency(self, s: str) -> int:
        from collections import Counter

        freq = Counter(s)
        seen = set()
        ans = 0
        for c in freq:
            if c in seen:
                continue
            if "0" <= c <= "9":
                mir = chr(ord("0") + ord("9") - ord(c))
            else:
                mir = chr(ord("a") + ord("z") - ord(c))
            seen.add(c)
            seen.add(mir)
            ans += abs(freq[c] - freq[mir])
        return ans
