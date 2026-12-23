"""
3941. Password Strength
https://leetcode.com/problems/password-strength/

Pattern: Score each distinct character by its class
Time: O(n)  Space: O(1)
Each distinct lowercase letter scores 1, uppercase 2, digit 3,
and special character from "!@#$" scores 5. Repeats count once.

EN:
Walk the distinct characters of the password. Add 1 for a
lowercase letter, 2 for an uppercase letter, 3 for a digit, and
5 for any remaining special character. The sum is the strength.

UZ:
Parolning turli belgilarini ko'rib chiqamiz. Kichik harf uchun 1,
katta harf uchun 2, raqam uchun 3 va qolgan maxsus belgi uchun 5
qo'shamiz. Yig'indi parol kuchidir.
"""


class Solution:
    def passwordStrength(self, password: str) -> int:
        score = 0
        for ch in set(password):
            if "a" <= ch <= "z":
                score += 1
            elif "A" <= ch <= "Z":
                score += 2
            elif "0" <= ch <= "9":
                score += 3
            else:
                score += 5
        return score
