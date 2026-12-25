"""
3661. Maximum Walls Destroyed by Robots
https://leetcode.com/problems/maximum-walls-destroyed-by-robots/

Pattern: Sort robots and DP on left/right shots
Time: O((n + m) log m)  Space: O(n + m)
Each robot fires one bullet left or right, up to its distance. A bullet
destroys every wall in range and stops at the next robot. A wall on a
robot can be destroyed by that robot. n, m ≤ 1e5.

EN:
Sort the robots by position. A wall standing on a robot is counted
once, because that robot can destroy it. Every other wall lies in one
gap: left of the first robot, between two robots, or right of the last
robot. The first gap depends only on whether the first robot fires
left, and the last gap depends only on whether the last robot fires
right. A middle gap depends on the left robot firing right and the
right robot firing left; the two shots may overlap, so the union is
counted once. Walk the robots from left to right and keep the best
destroyed count for each firing direction of the current robot.

UZ:
Robotlarni pozitsiya bo'yicha saralaymiz. Robot ustida turgan devor
bir marta sanaladi, chunki shu robot uni yo'q qila oladi. Boshqa har
bir devor bitta oraliqda yotadi: birinchi robotdan chapda, ikki robot
orasida yoki oxirgi robotdan o'ngda. Birinchi oraliq faqat birinchi
robotning chapga otishiga, oxirgi oraliq esa faqat oxirgi robotning
o'ngga otishiga bog'liq. O'rta oraliq chap robotning o'ngga va o'ng
robotning chapga otishiga bog'liq; ikki o'q ustma-ust tushishi
mumkin, shuning uchun birlashma bir marta sanaladi. Robotlarni
chapdan o'ngga yurib, joriy robotning har bir otish yo'nalishi uchun
eng yaxshi yo'q qilingan sonni saqlaymiz.
"""


class Solution:
    def maxWalls(self, robots: list[int], distance: list[int], walls: list[int]) -> int:
        import bisect
        n = len(robots)
        order = sorted(range(n), key=lambda i: robots[i])
        pos = [robots[i] for i in order]
        dist = [distance[i] for i in order]
        walls = sorted(walls)
        robot_set = set(pos)
        on_robot = sum(1 for w in walls if w in robot_set)

        def count_between(lo, hi, left_closed, right_closed):
            L = bisect.bisect_left(walls, lo) if left_closed else bisect.bisect_right(walls, lo)
            R = bisect.bisect_right(walls, hi) if right_closed else bisect.bisect_left(walls, hi)
            return max(0, R - L)

        def gap_cover(i, prev_right, cur_left):
            # walls with pos[i-1] < w < pos[i]
            glo, ghi = pos[i - 1], pos[i]
            a = bisect.bisect_right(walls, glo)
            b = bisect.bisect_left(walls, ghi)
            if a >= b:
                return 0
            right_reach = pos[i - 1] + dist[i - 1] if prev_right else pos[i - 1]
            left_reach = pos[i] - dist[i] if cur_left else pos[i]
            # covered by right shot: glo < w <= right_reach and w < ghi
            cover_r = 0
            if prev_right:
                cover_r = count_between(glo, min(ghi - 1, right_reach), False, True)
                # count_between uses wall values; ghi-1 may skip non-integer walls. Use index instead.
            # redo with indices for correctness on arbitrary ints
            cover = 0
            # left index of walls >= left_reach
            # union count
            rr = bisect.bisect_right(walls, right_reach) if prev_right else a
            rr = min(rr, b)
            left_from_right = max(0, rr - a) if prev_right else 0
            ll = bisect.bisect_left(walls, left_reach) if cur_left else b
            ll = max(ll, a)
            left_from_left = max(0, b - ll) if cur_left else 0
            # overlap
            if prev_right and cur_left:
                cover = left_from_right + left_from_left - max(0, min(rr, b) - max(a, ll))
            else:
                cover = left_from_right + left_from_left
            return cover

        left_reach = pos[0] - dist[0]
        first_left = count_between(left_reach, pos[0], True, False)
        # dp_left / dp_right: best walls from gaps finished so far, current robot fires left/right
        dp_left = first_left
        dp_right = 0
        for i in range(1, n):
            next_left = max(
                dp_left + gap_cover(i, False, True),
                dp_right + gap_cover(i, True, True),
            )
            next_right = max(
                dp_left + gap_cover(i, False, False),
                dp_right + gap_cover(i, True, False),
            )
            dp_left, dp_right = next_left, next_right
        right_reach = pos[-1] + dist[-1]
        last_right = count_between(pos[-1], right_reach, False, True)
        return on_robot + max(dp_left, dp_right + last_right)
