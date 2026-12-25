"""
3261. Count Substrings That Satisfy K-Constraint II
https://leetcode.com/problems/count-substrings-that-satisfy-k-constraint-ii/

Pattern: Farthest valid right for each start, then prefix counts
Time: O(n + q log n)  Space: O(n)
A binary substring satisfies the k-constraint when it has at
most k zeros or at most k ones. Each query asks how many such
substrings lie inside s[l..r]. n ≤ 1e5, queries ≤ 1e5.

EN:
Extending a window can only add zeros or ones, so once both
counts exceed k every longer window from the same start also
fails. A two-pointer scan therefore records, for each start,
the farthest right index whose window is still valid. Inside
a query, a start whose farthest right reaches the query end
contributes every end up to that query end. Earlier starts
stop at their stored farthest right. Prefix sums of those
lengths, plus a binary search for the first start that reaches
the query end, answer each query.

UZ:
Oynani uzaytirish faqat nol yoki bir qo'shishi mumkin,
shuning uchun ikkala sanoq k dan oshgach, shu boshlanishdan
uzunroq har bir oyna ham yaroqsiz bo'ladi. Ikki ko'rsatkichli
skaner har bir boshlanish uchun oyna hali yaroqli bo'lgan eng
uzoq o'ng indeksni yozadi. So'rov ichida eng uzoq o'ngi so'rov
oxiriga yetadigan boshlanish shu so'rov oxirigacha har bir
oxirni qo'shadi. Oldingi boshlanishlar o'z saqlangan eng uzoq
o'ngida to'xtaydi. Shu uzunliklarning prefiks yig'indilari va
so'rov oxiriga yetadigan birinchi boshlanishni ikkilik qidiruv
har bir so'rovga javob beradi.
"""


from typing import List


class Solution:
    def countKConstraintSubstrings(self, s: str, k: int, queries: List[List[int]]) -> List[int]:
        n = len(s)
        max_r = [0] * n
        right = 0
        zeros = ones = 0
        for left in range(n):
            while right < n:
                nz = zeros + (s[right] == "0")
                no = ones + (s[right] == "1")
                if nz > k and no > k:
                    break
                zeros, ones = nz, no
                right += 1
            max_r[left] = right - 1
            if s[left] == "0":
                zeros -= 1
            else:
                ones -= 1
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + (max_r[i] - i + 1)
        ans = []
        for l, r in queries:
            lo, hi = l, r + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if max_r[mid] >= r:
                    hi = mid
                else:
                    lo = mid + 1
            p = lo
            full = (r - p + 1) * (r - p + 2) // 2
            ans.append(pref[p] - pref[l] + full)
        return ans
