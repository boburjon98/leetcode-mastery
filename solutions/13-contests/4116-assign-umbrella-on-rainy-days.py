"""
4116. Assign Umbrella on Rainy Days
https://leetcode.com/problems/assign-umbrella-on-rainy-days/

Pattern: Simulation / greedy counts
Time: O(n)  Space: O(1) extra
Alice needs rain today+tomorrow; Bob needs rain today.

EN:
    Scan left→right with Alice/Bob receive counts. On a dry day → "None".
    If only Bob needs it → Bob. If both need it, give to the person with
    fewer receives so far (Alice on a tie). Counts increase only on receive.

UZ:
Chap→o'ng Alice/Bob olish sonlari bilan. Quruq kun → "None". Faqat Bob
kerak qilsa → Bob. Ikkalasi kerak qilsa, kamroq olganiga (tenglikda Alice).
Hisob faqat olganda oshadi.
"""

from typing import List


class Solution:
    def assignUmbrella(self, rain: List[int]) -> List[str]:
        n = len(rain)
        alice = bob = 0
        ans = []
        for i in range(n):
            need_a = i < n - 1 and rain[i] == 1 and rain[i + 1] == 1
            need_b = rain[i] == 1
            if need_a and need_b:
                if alice <= bob:
                    ans.append("Alice")
                    alice += 1
                else:
                    ans.append("Bob")
                    bob += 1
            elif need_a:
                ans.append("Alice")
                alice += 1
            elif need_b:
                ans.append("Bob")
                bob += 1
            else:
                ans.append("None")
        return ans
