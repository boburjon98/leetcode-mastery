"""
3994. Minimum Adjacent Swaps to Partition Array
https://leetcode.com/problems/minimum-adjacent-swaps-to-partition-array/

Pattern: Class inversions for a three-way partition
Time: O(n)  Space: O(n)
Count adjacent swaps needed to place values below a, then values in
[a, b], then values above b. n ≤ 1e5, and the count is modulo 1e9+7.

EN:
Label every value by its partition class: 0 below a, 1 inside
[a, b], and 2 above b. A good array is exactly the classes in
non-decreasing order. Each adjacent swap fixes one inversion between
two classes, so the minimum number of swaps is the number of pairs
where a larger class appears before a smaller class. Scan left to
right and, for the current class, add how many earlier values belong
to a larger class. Return that count modulo 1e9+7.

UZ:
Har qiymatni bo'linish sinfi bilan belgilaymiz: a dan kichiklar 0,
[a, b] ichidagilar 1 va b dan kattalar 2. Yaxshi massiv aynan
sinflarning kamaymaydigan tartibidir. Har qo'shni almashtirish ikki
sinf orasidagi bitta inversiyani tuzatadi, shuning uchun eng kam
almashtirishlar soni kattaroq sinf kichikroq sinfdan oldin kelgan
juftliklar sonidir. Chapdan o'ngga yuramiz va joriy sinf uchun
oldingi kattaroq sinf qiymatlari sonini qo'shamiz. Shu sonni 1e9+7
modulida qaytaramiz.
"""


class Solution:
    def minAdjacentSwaps(self, nums: list[int], a: int, b: int) -> int:
        MOD = 10**9 + 7
        cls = []
        for x in nums:
            if x < a:
                cls.append(0)
            elif x <= b:
                cls.append(1)
            else:
                cls.append(2)
        seen = [0, 0, 0]
        ans = 0
        for c in cls:
            # previous elements with larger class must swap past this one
            for prev in range(c + 1, 3):
                ans += seen[prev]
            seen[c] += 1
        return ans % MOD
