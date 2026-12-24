"""
3694. Distinct Points Reachable After Substring Removal
https://leetcode.com/problems/distinct-points-reachable-after-substring-removal/

Pattern: Count distinct displacement windows of length k
Time: O(n)  Space: O(n)
Remove exactly one substring of length k, then follow the
remaining moves from the origin. Count distinct end points.
n ≤ 1e5.

EN:
Moves are relative, so the final point is the total displacement
minus the displacement of the removed window. The total is fixed,
so two removals finish at the same point exactly when the two
windows have the same displacement. Record the position after
each prefix of moves, then collect the displacement of every
window of length k. The answer is the number of distinct window
displacements.

UZ:
Yurishlar nisbiy, shuning uchun yakuniy nuqta umumiy siljishdan
olib tashlangan oynaning siljishini ayirishdir. Umumiy siljish
o'zgarmas, shuning uchun ikki olib tashlash bir xil nuqtada
tugashi ikki oynaning siljishi bir xil bo'lishi bilan bir xil.
Har bir prefiks yurishdan keyingi holatni yozamiz, keyin
uzunligi k bo'lgan har bir oynaning siljishini yig'amiz. Javob
turli oyna siljishlari soni.
"""


class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        move = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
        n = len(s)
        px = [0] * (n + 1)
        py = [0] * (n + 1)
        for i, ch in enumerate(s):
            dx, dy = move[ch]
            px[i + 1] = px[i] + dx
            py[i + 1] = py[i] + dy
        seen = set()
        for i in range(n - k + 1):
            seen.add((px[i + k] - px[i], py[i + k] - py[i]))
        return len(seen)
