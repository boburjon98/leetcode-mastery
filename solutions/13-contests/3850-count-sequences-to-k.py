"""
3850. Count Sequences to K
https://leetcode.com/problems/count-sequences-to-k/

Pattern: Exponent vectors + meet-in-the-middle DP
Time: O(3^(n/2))  Space: O(3^(n/2))
Each nums[i]∈[1,6] is a (2,3,5) vector; × / ÷ / skip → ±v or 0.

EN:
    Factor k into (t2,t3,t5); other primes ⇒ 0. Split nums in half.
    For each half, DP over all choice sequences: keep / add / subtract
    the vector. Combine left L with right R when L+R = target.

UZ:
k ni (t2,t3,t5) ga ajratamiz; boshqa tub ⇒ 0. nums ni ikkiga bo'lamiz.
Har yarmda DP: vektorni saqlash / qo'shish / ayirish. L+R = target
bo'lganda chap va o'ngni birlashtiramiz.
"""

from collections import Counter
from typing import Dict, List, Tuple


class Solution:
    def countSequences(self, nums: List[int], k: int) -> int:
        LOOKUP = {
            1: (0, 0, 0),
            2: (1, 0, 0),
            3: (0, 1, 0),
            4: (2, 0, 0),
            5: (0, 0, 1),
            6: (1, 1, 0),
        }

        def factors(x: int) -> Tuple[int, int, int]:
            e2 = e3 = e5 = 0
            while x % 2 == 0:
                e2 += 1
                x //= 2
            while x % 3 == 0:
                e3 += 1
                x //= 3
            while x % 5 == 0:
                e5 += 1
                x //= 5
            return (e2, e3, e5) if x == 1 else (-1, -1, -1)

        def count(half: List[int]) -> Dict[Tuple[int, int, int], int]:
            dp: Counter = Counter({(0, 0, 0): 1})
            for x in half:
                a, b, c = LOOKUP[x]
                ndp: Counter = Counter()
                for (e2, e3, e5), cnt in dp.items():
                    ndp[(e2, e3, e5)] += cnt
                    ndp[(e2 + a, e3 + b, e5 + c)] += cnt
                    ndp[(e2 - a, e3 - b, e5 - c)] += cnt
                dp = ndp
            return dp

        t2, t3, t5 = factors(k)
        if t2 < 0:
            return 0
        mid = len(nums) // 2
        left = count(nums[:mid])
        right = count(nums[mid:])
        ans = 0
        for (d2, d3, d5), cnt in left.items():
            ans += cnt * right.get((t2 - d2, t3 - d3, t5 - d5), 0)
        return ans
