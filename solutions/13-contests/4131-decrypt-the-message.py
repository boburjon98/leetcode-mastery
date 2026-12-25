"""
4131. Decrypt the Message
https://leetcode.com/problems/decrypt-the-message/

Pattern: String parse + modular Caesar shift
Time: O(|s|)  Space: O(|s|) for the answer

EN:
Split on spaces. Each token is letters#key — take the last '#', parse the key,
reduce mod 26, and shift every letter backward with wrap-around
((c - 'a' - k) % 26). Join decrypted words with single spaces.

UZ:
Bo'shliq bo'yicha ajratamiz. Har token letters#key — oxirgi '#' ni topib,
kalitni o'qib, mod 26 ga tushiramiz, har harfni orqaga siljitamiz
((c - 'a' - k) % 26, aylanma). So'zlarni bitta bo'shliq bilan qo'shamiz.
"""


class Solution:
    def decryptMessage(self, s: str) -> str:
        words: list[str] = []
        for token in s.split(" "):
            i = token.rfind("#")
            letters, key = token[:i], int(token[i + 1 :])
            k = key % 26
            words.append(
                "".join(chr((ord(c) - 97 - k) % 26 + 97) for c in letters)
            )
        return " ".join(words)
