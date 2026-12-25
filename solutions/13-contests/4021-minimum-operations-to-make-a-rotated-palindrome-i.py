"""
4021. Minimum Operations to Make a Rotated Palindrome I
https://leetcode.com/problems/minimum-operations-to-make-a-rotated-palindrome-i/

Pattern: Try every left rotation, then equalize mirrored letters
Time: O(26^3 + n^2)  Space: O(n)
Increment a letter forward, wrapping z to a, or rotate left.
Make the string a palindrome with the fewest operations. n ≤ 2000.

EN:
A left rotation only chooses which character sits at each index, so
try every rotation and add its rotation count. After a rotation, each
mirrored pair must become the same letter, and a letter can only move
forward around the alphabet. Precompute the cheapest way to raise two
letters to one common letter, then sum that cost over the pairs. The
smallest total over all rotations is the answer.

UZ:
Chapga aylantirish faqat har bir indeksdagi belgini tanlaydi, shuning
uchun har bir aylanishni sinab, aylanishlar sonini qo'shamiz.
Aylanishdan keyin har bir ko'zgu juftlik bir xil harfga aylanishi
kerak, harf esa alifbo bo'ylab faqat oldinga yuradi. Ikki harfni bitta
umumiy harfga ko'tarishning eng arzon yo'lini oldindan hisoblaymiz,
so'ng shu narxni juftliklar bo'yicha yig'amiz. Barcha aylanishlar
orasidagi eng kichik yig'indi javobdir.
"""


class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        cost = [[0] * 26 for _ in range(26)]
        for x in range(26):
            for y in range(26):
                best = 10**9
                for t in range(26):
                    best = min(best, (t - x) % 26 + (t - y) % 26)
                cost[x][y] = best
        a = [ord(c) - 97 for c in s]
        ans = 10**9
        half = n // 2
        for r in range(n):
            ops = r
            for i in range(half):
                x = a[(i + r) % n]
                y = a[(n - 1 - i + r) % n]
                ops += cost[x][y]
                if ops >= ans:
                    break
            if ops < ans:
                ans = ops
        return ans
