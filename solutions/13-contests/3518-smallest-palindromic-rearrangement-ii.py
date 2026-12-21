"""
3518. Smallest Palindromic Rearrangement II
https://leetcode.com/problems/smallest-palindromic-rearrangement-ii/

Pattern: Count half permutations, then build the k-th half greedily
Time: O(n^2)  Space: O(n)
Return the k-th lexicographically smallest palindromic
permutation of a palindrome s, or "" if fewer than k exist.
n ≤ 1e4, k ≤ 1e6.

EN:
A palindrome is fixed by its first half and its middle letter.
Count the distinct permutations of the half, stopping once the
count reaches k. If that count is below k, return an empty
string. Otherwise build the half from left to right. For each
position, try letters from a to z. Place the letter when the
remaining halves still cover the current k; otherwise skip those
permutations and subtract their count from k. Mirror the finished
half around the middle letter.

UZ:
Palindrom birinchi yarmi va o'rta harfi bilan aniqlanadi.
Yarimning turli permutatsiyalarini sanaymiz va sanoq k ga
yetganda to'xtaymiz. Sanoq k dan kichik bo'lsa, bo'sh satr
qaytaramiz. Aks holda yarmini chapdan o'ngga quramiz. Har bir
pozitsiyada harflarni a dan z gacha sinaymiz. Qolgan yarimlar
joriy k ni qoplasa, harfni qo'yamiz; aks holda o'sha
permutatsiyalarni o'tkazib, ularning sonini k dan ayiramiz.
Tayyor yarmini o'rta harf atrofida aks ettiramiz.
"""


class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        half = [c // 2 for c in cnt]
        mid = ""
        for i in range(26):
            if cnt[i] % 2:
                mid = chr(97 + i)
                break
        m = len(s) // 2

        def ways(counts, length, cap):
            res = 1
            used = 0
            for c in counts:
                for i in range(1, c + 1):
                    used += 1
                    res = res * used // i
                    if res >= cap:
                        return cap
            return res

        if ways(half, m, k) < k:
            return ""
        first = []
        for pos in range(m):
            for c in range(26):
                if half[c] == 0:
                    continue
                half[c] -= 1
                w = ways(half, m - pos - 1, k)
                if w >= k:
                    first.append(chr(97 + c))
                    break
                k -= w
                half[c] += 1
        left = "".join(first)
        return left + mid + left[::-1]
