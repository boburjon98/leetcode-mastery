"""
3277. Maximum XOR Score Subarray Queries
https://leetcode.com/problems/maximum-xor-score-subarray-queries/

Pattern: Interval DP for the XOR score, then a range maximum
Time: O(n^2 + q)  Space: O(n^2)
The XOR score repeatedly replaces each value by its XOR with
the next value and drops the last element. For each query,
return the maximum score of any subarray inside [l, r].
n ≤ 2000, q ≤ 1e5.

EN:
One reduction step turns a subarray into the pairwise XORs of
neighbors, and repeating that leaves a single score. That score
of nums[i..j] equals the score of nums[i..j-1] XOR the score of
nums[i+1..j], so every subarray score can be filled by length.
The best score inside [i, j] is then the score of that interval,
or the best score of [i, j-1], or the best score of [i+1, j].
Each query reads that maximum in constant time.

UZ:
Bitta qisqartirish qadami qo'shni qiymatlarning XOR ini
hosil qiladi va takrorlash oxirida bitta ball qoladi. nums[i..j]
bali nums[i..j-1] bali bilan nums[i+1..j] balining XOR iga
teng, shuning uchun barcha qismmassiv ballarini uzunlik
bo'yicha to'ldirish mumkin. [i, j] ichidagi eng yaxshi ball
shu interval bali, yoki [i, j-1] dagi eng yaxshi ball, yoki
[i+1, j] dagi eng yaxshi ball. Har bir so'rov shu
maksimumini doimiy vaqtda o'qiydi.
"""


from typing import List


class Solution:
    def maximumSubarrayXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        score = [[0] * n for _ in range(n)]
        best = [[0] * n for _ in range(n)]
        for i in range(n):
            score[i][i] = nums[i]
            best[i][i] = nums[i]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                score[i][j] = score[i][j - 1] ^ score[i + 1][j]
                best[i][j] = max(score[i][j], best[i][j - 1], best[i + 1][j])
        return [best[l][r] for l, r in queries]
