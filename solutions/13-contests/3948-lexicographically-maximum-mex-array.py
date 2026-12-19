"""
3948. Lexicographically Maximum MEX Array
https://leetcode.com/problems/lexicographically-maximum-mex-array/

Pattern: Suffix MEX plus the shortest prefix that reaches it
Time: O(n)  Space: O(n)
Repeatedly cut a prefix, record its MEX, and keep the
lexicographically maximum sequence of those MEX values. n ≤ 1e5.

EN:
The MEX of a prefix never exceeds the MEX of the whole remaining
suffix, and the full suffix reaches that MEX. So the largest value we
can write next is the MEX of everything still left. Compute those
suffix MEX values from the right. Then, from the left, take the
shortest prefix whose MEX equals the current suffix MEX, append that
MEX, and continue on the rest. Taking the shortest such prefix leaves
the longest possible tail, which cannot make the first value smaller
and keeps later choices as free as possible.

UZ:
Prefiks MEX i qolgan suffiks MEX idan oshmaydi va butun suffiks shu
MEX ga yetadi. Shuning uchun keyingi yoziladigan eng katta qiymat
qolgan hammasining MEX i. Bu suffiks MEX larini o'ngdan hisoblaymiz.
Keyin chapdan, MEX i joriy suffiks MEX iga teng eng qisqa prefiksni
olamiz, shu MEX ni yozamiz va qolganida davom etamiz. Eng qisqa
shunday prefiks eng uzun dumini qoldiradi, birinchi qiymatni
kichraytirmaydi va keyingi tanlovlarni iloji boricha erkin qoldiradi.
"""


class Solution:
    def maximumMEX(self, nums: list[int]) -> list[int]:
        n = len(nums)
        # suffix mex
        suf = [0] * (n + 1)
        seen = set()
        m = 0
        for i in range(n - 1, -1, -1):
            seen.add(nums[i])
            while m in seen:
                m += 1
            suf[i] = m
        res = []
        i = 0
        while i < n:
            target = suf[i]
            seen = set()
            cur = 0
            j = i
            while j < n:
                seen.add(nums[j])
                while cur in seen:
                    cur += 1
                j += 1
                if cur == target:
                    break
            res.append(target)
            i = j
        return res
