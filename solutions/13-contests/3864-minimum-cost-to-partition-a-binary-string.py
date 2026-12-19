"""
3864. Minimum Cost to Partition a Binary String
https://leetcode.com/problems/minimum-cost-to-partition-a-binary-string/

Pattern: Equal-split segment DP
Time: O(n)  Space: O(n)
A segment costs flatCost with no 1s, else L·X·encCost. Even-length
segments may split into two equal halves. n ≤ 1e5.

EN:
Prefix ones give X for any segment in O(1). Only segments reachable by
repeated equal splits of [0, n) matter, so enumerate those (start, length)
pairs. Process them from short to long. The base cost is the keep-whole
price. If the length is even, also take the sum of the two already-solved
halves, and store the minimum. The answer is the cost of the full string.

UZ:
Prefiks 1 lar X ni O(1) da beradi. Faqat [0, n) ni teng bo'laklashdan
chiqadigan (start, length) segmentlar kerak. Ularni kaltadan uzunga
qayta ishlaymiz. Asosiy narx — butun qoldirish. Uzunlik juft bo'lsa,
allaqachon yechilgan ikki yarim narx yig'indisini ham olamiz va
minimum ni saqlaymiz. Javob — butun satr narxi.
"""


class Solution:
    def minCost(self, s: str, encCost: int, flatCost: int) -> int:
        n = len(s)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + (1 if s[i] == "1" else 0)

        # dp[(l, length)] for segments reachable by equal splits from [0, n)
        segments = [(0, n)]
        seen = {(0, n)}
        idx = 0
        while idx < len(segments):
            l, length = segments[idx]
            idx += 1
            if length % 2 == 0:
                half = length // 2
                for nl in (l, l + half):
                    key = (nl, half)
                    if key not in seen:
                        seen.add(key)
                        segments.append(key)

        best = {}
        for l, length in reversed(segments):
            ones = pref[l + length] - pref[l]
            base = flatCost if ones == 0 else length * ones * encCost
            if length % 2 == 0:
                half = length // 2
                base = min(base, best[(l, half)] + best[(l + half, half)])
            best[(l, length)] = base
        return best[(0, n)]
