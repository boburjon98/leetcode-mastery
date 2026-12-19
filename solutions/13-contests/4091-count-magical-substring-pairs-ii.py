"""
4091. Count Magical Substring Pairs II
https://leetcode.com/problems/count-magical-substring-pairs-ii/

Pattern: Distinct-char split frequencies
Time: O(26 · n log 26) ≈ O(n)  Space: O(26 · n)
Magical ⇔ left/right substrings (split after j) share the same distinct count.

EN:
    Precompute nxt[i][c] = next index ≥ i of char c. For each split j,
    last[] holds latest left occurrences; sort those positions to bucket
    how many left endings have exactly d distinct chars. Same for right
    via nxt[j+1]. Add left_freq[d] * right_freq[d] for d = 1..26.

UZ:
nxt[i][c] — i dan keyingi c indeksi. Har bir j ajratishda last[] chap
oxirgi uchrashlar; tartiblab aniq d distinct bo'lgan chap oxirlarni
guruhlaymiz. O'ng tomon nxt[j+1] bilan. left_freq[d]*right_freq[d]
ni qo'shamiz (d=1..26).
"""

class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        nxt = [[n] * 26 for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            nxt[i] = nxt[i + 1][:]
            nxt[i][ord(s[i]) - 97] = i
        last = [-1] * 26
        ans = 0
        for j in range(n - 1):
            last[ord(s[j]) - 97] = j
            left_pos = sorted(
                [last[c] for c in range(26) if last[c] >= 0], reverse=True
            )
            left_freq = [0] * 27
            m = len(left_pos)
            for t in range(m):
                lo = left_pos[t + 1] + 1 if t + 1 < m else 0
                hi = left_pos[t]
                left_freq[t + 1] = hi - lo + 1

            right_pos = sorted(
                [nxt[j + 1][c] for c in range(26) if nxt[j + 1][c] < n]
            )
            m = len(right_pos)
            right_freq = [0] * 27
            for t in range(m):
                lo = right_pos[t]
                hi = right_pos[t + 1] - 1 if t + 1 < m else n - 1
                right_freq[t + 1] = hi - lo + 1

            for d in range(1, 27):
                ans += left_freq[d] * right_freq[d]
        return ans
