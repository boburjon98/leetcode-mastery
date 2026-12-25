"""
3680. Generate Schedule
https://leetcode.com/problems/generate-schedule/

Pattern: Backtrack matches, preferring teams with more games left
Time: exponential worst case, fast with this order for n ≤ 50
Space: O(n^2)
Each ordered pair of distinct teams plays once, one match per
day, and no team plays on consecutive days. n ≤ 50.

EN:
List every ordered match and mark them unused. Build the
schedule one day at a time. A match can be placed only when
neither team played on the previous day. Among those matches,
try first the ones whose two teams still have the most matches
left. If a choice leads to a dead end, undo it and try the next
match. If every match is placed, return the schedule. If no
order works, including n = 2, 3, and 4, return an empty list.

UZ:
Har bir tartiblangan o'yinni yozamiz va ularni ishlatilmagan
deb belgilaymiz. Jadvalni kunma-kun quramiz. O'yin faqat ikkala
jamoa oldingi kuni o'ynamagan bo'lsa qo'yiladi. Shu o'yinlar
orasidan avval ikkala jamoasida hali ko'proq o'yin qolganlarini
sinaymiz. Tanlov boshi berk ko'chaga olib kelsa, uni bekor
qilib keyingi o'yinni sinaymiz. Barcha o'yinlar qo'yilsa,
jadvalni qaytaramiz. Hech bir tartib ishlamasa, jumladan n = 2,
3 va 4 da, bo'sh ro'yxat qaytaramiz.
"""

from typing import List


class Solution:
    def generateSchedule(self, n: int) -> List[List[int]]:
        matches = [[i, j] for i in range(n) for j in range(n) if i != j]
        used = [False] * len(matches)
        schedule = []
        rem = [2 * (n - 1)] * n
        total = len(matches)

        def search(last_home, last_away):
            if len(schedule) == total:
                return True
            order = []
            for idx, (home, away) in enumerate(matches):
                if used[idx]:
                    continue
                if home == last_home or home == last_away or away == last_home or away == last_away:
                    continue
                order.append((-(rem[home] + rem[away]), idx))
            order.sort()
            for _, idx in order:
                home, away = matches[idx]
                used[idx] = True
                rem[home] -= 1
                rem[away] -= 1
                schedule.append([home, away])
                if search(home, away):
                    return True
                schedule.pop()
                rem[home] += 1
                rem[away] += 1
                used[idx] = False
            return False

        import sys
        sys.setrecursionlimit(max(sys.getrecursionlimit(), total + 50))
        if search(-1, -1):
            return schedule
        return []
