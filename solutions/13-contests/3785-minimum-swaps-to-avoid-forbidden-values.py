"""
3785. Minimum Swaps to Avoid Forbidden Values
https://leetcode.com/problems/minimum-swaps-to-avoid-forbidden-values/

Pattern: Conflict counts and swap lower bounds
Time: O(n)  Space: O(n)
Rearrange nums so no index keeps its forbidden value. n ≤ 1e5.

EN:
A value v is impossible to place when its copies in nums plus the
indices that forbid v exceed n. Those copies cannot all avoid the
forbidden indices, so the answer is -1.

Otherwise count the currently bad indices, and count how many bad
indices hold each value. If nothing is bad, the answer is 0. One swap
fixes at most two bad indices, so at least ceil(bad / 2) swaps are
needed. All bad indices that hold the same value v also need separate
swaps: swapping two of them leaves both equal to v, so each of those
indices must trade with a position that does not hold v. The most
frequent bad value therefore needs at least that many swaps. When the
placement is feasible, the larger of these two lower bounds is always
reachable, and that maximum is the answer.

UZ:
v qiymatini joylash nums dagi nusxalari va v ni taqiqlagan indekslar
yig'indisi n dan oshsa mumkin emas. Bu nusxalar taqiqlangan
indekslardan qochib bo'lmaydi, shuning uchun javob -1.

Aks holda hozir yomon indekslarni va har bir qiymatni ushlab turgan
yomon indekslarni sanaymiz. Hech narsa yomon bo'lmasa, javob 0. Bitta
almashtirish ko'pi bilan ikkita yomon indeksni tuzatadi, shuning uchun
kamida ceil(bad / 2) almashtirish kerak. Bir xil v qiymatini ushlagan
yomon indekslar ham alohida almashtirish talab qiladi: ikkitasini
o'zaro almashtirish ikkalasini ham v qilib qoldiradi, shuning uchun
har biri v ni ushlamagan joy bilan almashishi kerak. Eng ko'p uchragan
yomon qiymat shuncha almashtirishni talab qiladi. Joylashtirish mumkin
bo'lsa, shu ikki quyi chegaraning kattasi doim erishiladi va javob
shu maksimum.
"""

from collections import Counter


class Solution:
    def minSwaps(self, nums: list[int], forbidden: list[int]) -> int:
        n = len(nums)
        cnt_nums = Counter(nums)
        cnt_forb = Counter(forbidden)
        for v, c in cnt_nums.items():
            if c + cnt_forb[v] > n:
                return -1
        bad = 0
        bad_by_val = Counter()
        for a, b in zip(nums, forbidden):
            if a == b:
                bad += 1
                bad_by_val[a] += 1
        if bad == 0:
            return 0
        return max((bad + 1) // 2, max(bad_by_val.values()))
