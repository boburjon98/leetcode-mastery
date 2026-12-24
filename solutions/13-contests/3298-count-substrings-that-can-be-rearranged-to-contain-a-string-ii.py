"""
3298. Count Substrings That Can Be Rearranged to Contain a String II
https://leetcode.com/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/

Pattern: Sliding window that counts covered starts
Time: O(n)  Space: O(1)
Count substrings of word1 that contain every letter of word2
at least as many times as word2 does. word1 ≤ 1e6.

EN:
A substring can be rearranged to start with word2 exactly when
it has at least the letter counts of word2. Scan word1 from
left to right and keep the letter counts of the current window.
While the window already covers word2, every extension of that
window to the right is also valid, so add the number of those
endings and then drop the left character. Each valid substring
is counted once, at the moment its left end is the left end of
a covering window.

UZ:
Qism satrni word2 bilan boshlanadigan qilib qayta joylash
mumkin, agar unda word2 harflari kamida word2 dagidek ko'p
bo'lsa. word1 ni chapdan o'ngga ko'rib, joriy oyna harf
sonlarini saqlaymiz. Oyna word2 ni allaqachon qoplasa, shu
oynaning o'ngga har bir uzaytmasi ham yaroqli, shuning uchun
shu tugashlar sonini qo'shamiz va keyin chap belgini
tashlaymiz. Har bir yaroqli qism satr bir marta, chap uchi
qoplaydigan oynaning chap uchi bo'lgan paytda sanaladi.
"""


class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        need = [0] * 26
        for ch in word2:
            need[ord(ch) - 97] += 1
        missing = sum(1 for x in need if x)
        have = [0] * 26
        ans = 0
        left = 0
        n = len(word1)
        for right, ch in enumerate(word1):
            idx = ord(ch) - 97
            have[idx] += 1
            if need[idx] and have[idx] == need[idx]:
                missing -= 1
            while missing == 0:
                ans += n - right
                out = ord(word1[left]) - 97
                if need[out] and have[out] == need[out]:
                    missing += 1
                have[out] -= 1
                left += 1
        return ans
