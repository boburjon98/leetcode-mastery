"""
4105. Repeated String Match II
https://leetcode.com/problems/repeated-string-match-ii/

Pattern: Periodic offset check (no materializing huge strings)
Time: O(n^2 * m)  Space: O(1)
n = |a|, m = |b|; x, y up to 1e9

EN:
Need b repeated y times as a substring of a repeated x times. If |b|*y >
|a|*x, impossible. Starts that differ by |a| see the same characters, so try
at most min(|a|, |a|*x - |b|*y + 1) offsets. For each start s, compare
a[(s+i)%n] with b[i%m] for min(|b|*y, n*m) positions — after n*m chars both
periods realign, so further matches repeat.

UZ:
b ni y marta takrorlash a ni x marta takrorlash ichida substring bo'lishi
kerak. |b|*y > |a|*x bo'lsa mumkin emas. |a| farqli start bir xil belgilarni
ko'radi — max min(|a|, |a|*x-|b|*y+1) ta offset. Har s uchun a[(s+i)%n] va
b[i%m] ni min(|b|*y, n*m) ta joyda solishtiramiz; n*m dan keyin periodlar
qayta moslashadi.
"""


class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        n, m = len(a), len(b)
        if m * y > n * x:
            return False
        limit = min(m * y, n * m)
        starts = min(n, n * x - m * y + 1)
        for s in range(starts):
            if all(a[(s + i) % n] == b[i % m] for i in range(limit)):
                return True
        return False
