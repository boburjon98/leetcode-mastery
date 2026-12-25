"""
3660. Jump Game IX
https://leetcode.com/problems/jump-game-ix/

Pattern: Prefix maximum, then a right-to-left suffix minimum
Time: O(n)  Space: O(n)
From i, jump right only onto a smaller value and left only
onto a larger value. For every start, return the largest
value reachable by any sequence of jumps. n ≤ 1e5.

EN:
A left jump can only raise the current value, so the best
value available without leaving the prefix is the prefix
maximum. From that prefix maximum, a right jump is possible
exactly when some later value is strictly smaller. Landing
there, and then moving on, lets the start reach whatever the
next index can reach. Scan from the right while tracking the
suffix minimum. If the prefix maximum is larger than that
suffix minimum, the answer equals the answer already computed
for the next index. Otherwise the answer is the prefix maximum.

UZ:
Chapga sakrash joriy qiymatni faqat oshiradi, shuning uchun
prefiksdan chiqmasdan yetiladigan eng yaxshi qiymat prefiks
maksimumidir. Shu prefiks maksimumidan o'ngga sakrash faqat
keyinroq qat'iy kichikroq qiymat bo'lganda mumkin. U yerga
tushib, keyin davom etish boshlang'ich indeksga keyingi
indeks yeta oladigan har qanday qiymatga yetish imkonini
beradi. O'ngdan chapga yurib suffiks minimumini saqlaymiz.
Agar prefiks maksimumi shu suffiks minimumidan katta bo'lsa,
javob keyingi indeks uchun allaqachon hisoblangan javobga
teng. Aks holda javob prefiks maksimumidir.
"""


from typing import List


class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pmax = [0] * n
        pmax[0] = nums[0]
        for i in range(1, n):
            pmax[i] = max(pmax[i - 1], nums[i])
        ans = [0] * n
        smin = 10**18
        for i in range(n - 1, -1, -1):
            if i + 1 < n and pmax[i] > smin:
                ans[i] = ans[i + 1]
            else:
                ans[i] = pmax[i]
            smin = min(smin, nums[i])
        return ans
