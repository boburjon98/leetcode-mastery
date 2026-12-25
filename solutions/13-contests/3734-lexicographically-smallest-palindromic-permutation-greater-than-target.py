"""
3734. Lexicographically Smallest Palindromic Permutation Greater Than Target
https://leetcode.com/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/

Pattern: Match a palindrome prefix, then raise the next letter
Time: O(26 n)  Space: O(n)
Return the smallest palindromic permutation of s that is strictly
greater than target, or an empty string if none exists. n ≤ 300.

EN:
A palindrome permutation exists only when at most one letter has an
odd count. The answer shares the longest possible prefix with
target and then uses the smallest feasible greater letter. For each
split, the matched prefix is forced onto the first half, including
the middle letter. The next position then takes the smallest letter
that still beats target, and the unused pairs fill the rest of the
first half from a to z. Trying longer matched prefixes first yields
the smallest palindrome that is strictly greater than target.

UZ:
Palindrom permutatsiya faqat ko'pi bilan bitta harf toq marta
uchraganda mavjud. Javob target bilan eng uzun mumkin bo'lgan
prefiksni bo'lishadi va keyin eng kichik yaroqli kattaroq harfni
ishlatadi. Har bir bo'linishda mos prefiks birinchi yarmga,
o'rta harf ham, majburan qo'yiladi. Keyingi pozitsiya targetdan
katta bo'ladigan eng kichik harfni oladi, qolgan juftlar esa
birinchi yarmining qolgan qismini a dan z gacha to'ldiradi.
Uzunroq mos prefikslarni avval sinash targetdan qat'iy katta eng
kichik palindromni beradi.
"""

class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        odds = [i for i in range(26) if cnt[i] % 2]
        if len(odds) > 1:
            return ""
        mid = odds[0] if odds else -1

        def try_len(L: int) -> str:
            # Match target[:L], make position L strictly greater, then fill minimally.
            left = cnt[:]
            half = [-1] * (n // 2)
            mid_used = False

            def place_pair(i: int, c: int) -> bool:
                if left[c] < 2:
                    return False
                left[c] -= 2
                half[i] = c
                return True

            # Force characters required by the matched prefix.
            for i in range(L):
                j = n - 1 - i
                c = ord(target[i]) - 97
                if i > j:
                    if ord(target[j]) - 97 != c:
                        return ""
                    continue
                if i == j:
                    if mid != c or left[c] < 1:
                        return ""
                    left[c] -= 1
                    mid_used = True
                    continue
                if half[i] != -1:
                    if half[i] != c:
                        return ""
                    continue
                if not place_pair(i, c):
                    return ""

            if L == n:
                return ""

            j = n - 1 - L
            need = ord(target[L]) - 97
            if L > j:
                if half[j] <= need:
                    return ""
            elif L == j:
                if mid <= need or left[mid] < 1:
                    return ""
                left[mid] -= 1
                mid_used = True
            else:
                placed = False
                for c in range(need + 1, 26):
                    if place_pair(L, c):
                        placed = True
                        break
                if not placed:
                    return ""

            for i in range(L + 1, n // 2):
                placed = False
                for c in range(26):
                    if place_pair(i, c):
                        placed = True
                        break
                if not placed:
                    return ""
            if n % 2 and not mid_used:
                if left[mid] < 1:
                    return ""
                left[mid] -= 1

            half_s = "".join(chr(97 + x) for x in half)
            if n % 2:
                return half_s + chr(97 + mid) + half_s[::-1]
            return half_s + half_s[::-1]

        for L in range(n - 1, -1, -1):
            cand = try_len(L)
            if cand and cand > target:
                return cand
        return ""
