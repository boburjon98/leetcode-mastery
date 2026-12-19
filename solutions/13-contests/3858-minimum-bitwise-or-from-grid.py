"""
3858. Minimum Bitwise OR From Grid
https://leetcode.com/problems/minimum-bitwise-or-from-grid/

Pattern: Clear OR bits from high to low when every row can comply
Time: O(B m n)  Space: O(1)
Choose one value from each row and minimize their bitwise OR.
m * n ≤ 1e5 and values ≤ 1e5, so B is a small bit length.

EN:
Start with every bit that appears in the grid set in the answer mask.
Try clearing bits from the highest down. A trial mask is feasible
when every row still has a value whose bits all lie inside that mask.
If the trial works, keep the cleared bit; otherwise that bit must stay
set, because some row has no compatible choice. Clearing a higher bit
is always better than any combination of lower bits, so the greedy
scan yields the minimum OR.

UZ:
Javob niqobida to'rdagi barcha bitlarni o'rnatilgan holda boshlaymiz.
Bitlarni eng yuqorisidan pastga tozalashga urinamiz. Sinov niqobi,
har bir qatorda bitlari shu niqob ichida qoladigan qiymat bo'lsa,
mumkin. Sinov ishlasa, tozalangan bitni saqlaymiz; aks holda bu bit
o'rnatilgan qolishi kerak, chunki biror qatorda mos tanlov yo'q.
Yuqori bitni tozalash pastki bitlarning har qanday birikmasidan
doimo yaxshiroq, shuning uchun ochko'z yurish minimal OR ni beradi.
"""


class Solution:
    def minimumOR(self, grid: list[list[int]]) -> int:
        bits = max(max(row) for row in grid).bit_length()
        mask = (1 << bits) - 1
        for b in range(bits - 1, -1, -1):
            trial = mask & ~(1 << b)
            ok = True
            for row in grid:
                if not any((x & ~trial) == 0 for x in row):
                    ok = False
                    break
            if ok:
                mask = trial
        return mask
