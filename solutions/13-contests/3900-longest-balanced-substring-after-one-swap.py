"""
3900. Longest Balanced Substring After One Swap
https://leetcode.com/problems/longest-balanced-substring-after-one-swap/

Pattern: Prefix balance with one-swap length caps
Time: O(n log n)  Space: O(n)
After at most one swap, take the longest substring with equally many
0s and 1s. n ≤ 1e5.

EN:
Write +1 for '1' and -1 for '0'. A substring is balanced exactly when
its two prefix balances are equal, so the balance difference is 0.
A swap of two equal characters changes nothing. A swap that exchanges
a character inside the chosen substring with one outside changes that
substring's balance by 2. The only useful differences are therefore
0, +2, and -2.

Difference 0 needs no swap, and the longest such substring has length
at most n. Difference +2 means the substring has two extra 1s. One
swap can repair it only when some 0 remains outside, so the substring
can use at most zeros - 1 zeros and its length is at most 2 * zeros.
Difference -2 is symmetric and is capped by 2 * ones. For each right
end, binary search the earliest prefix index that is still inside the
length cap and has the required balance. The best length over all
right ends and all three differences is the answer. The empty
substring is balanced, so the answer is 0 when no positive length
works.

UZ:
'1' uchun +1, '0' uchun -1 yozamiz. Qismsatr faqat ikki prefiks
balansi teng bo'lganda, ya'ni farq 0 bo'lganda muvozanatli. Bir xil
belgilarni almashtirish hech narsani o'zgartirmaydi. Tanlangan
qismsatr ichidagi belgini tashqaridagi bilan almashtirish balansni
2 ga o'zgartiradi. Shuning uchun foydali farqlar faqat 0, +2 va -2.

Farq 0 almashtirish talab qilmaydi va bunday eng uzun qismsatr
uzunligi ko'pi bilan n. Farq +2 qismsatrda ikkita ortiqcha 1 borligini
bildiradi. Bitta almashtirish uni faqat tashqarida 0 qolganda
tuzatadi, shuning uchun qismsatr ko'pi bilan zeros - 1 ta nol oladi
va uzunligi 2 * zeros dan oshmaydi. Farq -2 simmetrik va 2 * ones
bilan cheklanadi. Har o'ng chegara uchun uzunlik chegarasida qolgan
va kerakli balansga ega eng erta prefiks indeksini ikkilik qidiruv
bilan topamiz. Barcha o'ng chegaralar va uchala farq bo'yicha eng
yaxshi uzunlik javob. Bo'sh qismsatr muvozanatli, shuning uchun
musbat uzunlik bo'lmasa javob 0.
"""

import bisect
from collections import defaultdict


class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        zeros = s.count("0")
        ones = n - zeros
        pref = [0] * (n + 1)
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i] + (1 if ch == "1" else -1)
        pos = defaultdict(list)
        for i, v in enumerate(pref):
            pos[v].append(i)
        best = 0
        for diff, maxlen in ((0, n), (2, 2 * zeros), (-2, 2 * ones)):
            if maxlen <= 0:
                continue
            for r in range(1, n + 1):
                target = pref[r] - diff
                arr = pos.get(target)
                if not arr:
                    continue
                lo = max(0, r - maxlen)
                k = bisect.bisect_left(arr, lo)
                if k < len(arr) and arr[k] <= r:
                    best = max(best, r - arr[k])
        return best
