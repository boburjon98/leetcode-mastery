"""
3720. Lexicographically Smallest Permutation Greater Than Target
https://leetcode.com/problems/lexicographically-smallest-permutation-greater-than-target/

Pattern: Rightmost feasible pivot, then the smallest greater letter
Time: O(26 * n)  Space: O(1)
Return the lexicographically smallest permutation of s that is
strictly greater than target, or an empty string if none exists.
1 ≤ n ≤ 300.

EN:
Count the letters of s. Scan target from left to right while the
remaining letters can still match the current target letter. At each
position, if some unused letter is strictly greater than target[i],
remember i as a possible first difference. The rightmost such index
gives the smallest permutation that is still greater than target.
If no index works, return an empty string. Otherwise rebuild the
answer: copy the target prefix before that index, place the smallest
unused letter greater than the target letter there, and append the
remaining letters in sorted order.

UZ:
s harflarini sanaymiz. Qolgan harflar joriy target harfiga hali
mos kela olsa, targetni chapdan o'ngga ko'rib chiqamiz. Har bir
pozitsiyada ishlatilmagan biror harf target[i] dan qat'iy katta
bo'lsa, i ni birinchi farq bo'lishi mumkin bo'lgan joy deb
eslab qolamiz. Eng o'ng shunday indeks targetdan katta bo'lgan
eng kichik permutatsiyani beradi. Hech bir indeks yaramasa, bo'sh
satr qaytaramiz. Aks holda javobni yig'amiz: o'sha indeksgacha
target prefiksini ko'chiramiz, u yerga target harfidan katta eng
kichik ishlatilmagan harfni qo'yamiz va qolgan harflarni tartiblab
qo'shamiz.
"""


class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        n = len(s)
        best_i = -1
        for i in range(n):
            ti = ord(target[i]) - 97
            if any(cnt[c] > 0 for c in range(ti + 1, 26)):
                best_i = i
            if cnt[ti] == 0:
                break
            cnt[ti] -= 1
        if best_i < 0:
            return ""
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        ans = []
        for i in range(best_i):
            ti = ord(target[i]) - 97
            cnt[ti] -= 1
            ans.append(target[i])
        ti = ord(target[best_i]) - 97
        for c in range(ti + 1, 26):
            if cnt[c]:
                cnt[c] -= 1
                ans.append(chr(c + 97))
                break
        for c in range(26):
            if cnt[c]:
                ans.append(chr(c + 97) * cnt[c])
        return "".join(ans)
