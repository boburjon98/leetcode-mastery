"""
3679. Minimum Discards to Balance Inventory
https://leetcode.com/problems/minimum-discards-to-balance-inventory/

Pattern: Keep an arrival unless its type already fills the window
Time: O(n)  Space: O(n)
In every window of w days, each item type may be kept at most m
times. Discard only on the arrival day. n ≤ 1e5.

EN:
An arrival can be discarded only on its own day, and a later
kept item cannot be removed. So keep the arrival whenever its
type has been kept fewer than m times in the current w-day
window, and discard it otherwise. For each type, store the days
of its kept arrivals in a queue. Before deciding, drop days
that have left the window. The number of forced discards is the
minimum, because every kept arrival is still allowed and every
discarded arrival was impossible to keep.

UZ:
Kelgan narsani faqat o'z kunida tashlash mumkin va keyin
saqlangan narsani olib tashlab bo'lmaydi. Shuning uchun joriy
w kunlik oynada shu tur m martadan kam saqlangan bo'lsa,
kelganni saqlaymiz, aks holda tashlaymiz. Har bir tur uchun
saqlangan kelish kunlarini navbatda saqlaymiz. Qaror qilishdan
oldin oynadan chiqqan kunlarni olib tashlaymiz. Majburiy
tashlashlar soni eng kami, chunki har bir saqlangan kelish hali
ham ruxsat etilgan va har bir tashlangan kelishni saqlab
bo'lmas edi.
"""

from typing import List
from collections import defaultdict, deque


class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        kept = defaultdict(deque)
        discarded = 0
        for i, item in enumerate(arrivals):
            queue = kept[item]
            while queue and queue[0] <= i - w:
                queue.popleft()
            if len(queue) == m:
                discarded += 1
            else:
                queue.append(i)
        return discarded
