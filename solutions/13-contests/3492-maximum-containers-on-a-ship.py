"""
3492. Maximum Containers on a Ship
https://leetcode.com/problems/maximum-containers-on-a-ship/

Pattern: Minimum of deck capacity and weight capacity
Time: O(1)  Space: O(1)
An n by n deck holds one container of weight w per cell.
Return the largest number of containers whose total weight
does not exceed maxWeight.

EN:
The deck can hold at most n*n containers. The weight limit
allows at most maxWeight // w containers. The answer is
the smaller of those two bounds.

UZ:
Paluba ko'pi bilan n*n konteyner sig'diradi. Og'irlik
chegarasi ko'pi bilan maxWeight // w konteynerga ruxsat
beradi. Javob shu ikki chegaraning kichigidir.
"""


class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        return min(n * n, maxWeight // w)
