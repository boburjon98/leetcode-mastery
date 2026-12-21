"""
4025. Minimize the Maximum Waiting Time at Synchronized Traffic Lights
https://leetcode.com/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/

Pattern: Assign every car to the longest green light
Time: O(n + m)  Space: O(1)
Each car picks one synchronized light. Waiting time is 0 when
arrivalTime % period is still inside that light's green phase,
otherwise period - arrivalTime % period. Minimize the maximum
wait. period ≤ 1e9, lights ≤ 1e4, cars ≤ 1e5.

EN:
Lights have no capacity limit, so each car chooses on its own.
A car can wait 0 exactly when its phase is shorter than the
longest green light. Otherwise every light is already red, and
the wait is the time left until the next cycle. The penalty is
the largest such unavoidable wait.

UZ:
Chiroqlarda sig'im cheklovi yo'q, shuning uchun har bir mashina
o'zi tanlaydi. Mashina faqat fazasi eng uzun yashil chiroqdan
qisqa bo'lganda 0 kutadi. Aks holda barcha chiroqlar allaqachon
qizil va kutish keyingi siklgacha qolgan vaqt. Jarima shu
muqarrar kutishlarning eng kattasi.
"""


class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        longest = max(lights)
        penalty = 0
        for t in arrivalTime:
            r = t % period
            if r >= longest:
                wait = period - r
                if wait > penalty:
                    penalty = wait
        return penalty
