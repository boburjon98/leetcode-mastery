"""
3646. Next Special Palindrome Number
https://leetcode.com/problems/next-special-palindrome-number/

Pattern: Precompute special palindromes, then binary search
Time: O(P + log P) after a one-time build  Space: O(P)
A special number is a palindrome in which digit k appears exactly k
times. 0 ≤ n ≤ 1e15, so the successor fits in at most 19 digits.

EN:
Only digits 1 through 9 can appear, and each chosen digit k contributes
exactly k copies, so the candidate lengths are small. Enumerate every
nonempty subset of digits whose length is at most 19. A palindrome can
use that subset only when the odd-length case has exactly one odd digit
and the even-length case has none. Build every distinct left half from
half of each digit count, mirror it around the optional center, and
store the resulting numbers. After the list is sorted, the answer is
the first stored value strictly greater than n.

UZ:
Faqat 1 dan 9 gacha raqamlar qatnashishi mumkin va tanlangan har bir k
raqami aynan k marta keladi, shuning uchun nomzod uzunliklari kichik.
Uzunligi 19 dan oshmaydigan har bir bo'sh bo'lmagan raqam to'plamini
ko'rib chiqamiz. Palindrom bu to'plamni faqat toq uzunlikda aynan bitta
toq raqam, juft uzunlikda esa toq raqam bo'lmaganda ishlata oladi. Har
raqam sonining yarmidan barcha farqli chap yarimlarni quramiz, ularni
ixtiyoriy markaz atrofida aks ettiramiz va hosil bo'lgan sonlarni
saqlaymiz. Ro'yxat saralangach, javob n dan qat'iy katta birinchi
saqlangan qiymatdir.
"""


class Solution:
    _vals = None

    def specialPalindrome(self, n: int) -> int:
        import bisect

        if Solution._vals is None:
            vals = []

            def consider(digits):
                total = sum(digits)
                if total > 19:
                    return
                odd = [d for d in digits if d % 2]
                if total % 2:
                    if len(odd) != 1:
                        return
                    center = str(odd[0])
                else:
                    if odd:
                        return
                    center = ""
                half_len = total // 2
                left = {d: d // 2 for d in digits}
                seq = []

                def rec():
                    if len(seq) == half_len:
                        s = "".join(seq) + center + "".join(reversed(seq))
                        vals.append(int(s))
                        return
                    for d in digits:
                        if left[d]:
                            left[d] -= 1
                            seq.append(str(d))
                            rec()
                            seq.pop()
                            left[d] += 1

                rec()

            for mask in range(1, 1 << 9):
                consider([i + 1 for i in range(9) if mask & (1 << i)])
            vals.sort()
            Solution._vals = vals

        i = bisect.bisect_right(Solution._vals, n)
        return Solution._vals[i]
