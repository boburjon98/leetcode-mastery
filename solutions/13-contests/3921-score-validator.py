"""
3921. Score Validator
https://leetcode.com/problems/score-validator/

Pattern: Left-to-right score simulation with a wicket stop
Time: O(n)  Space: O(1)
Numeric events and extras add to the score. A wicket increases the
counter, and processing stops when the counter reaches 10.

EN:
Walk the events in order. A numeric string adds its integer value.
"WD" and "NB" each add one. "W" adds nothing to the score and raises
the counter by one. Stop as soon as the counter becomes 10, ignoring
any later events. The answer is the final score and counter.

UZ:
Hodisalarni tartib bilan yuramiz. Raqamli satr o'z butun qiymatini
qo'shadi. "WD" va "NB" har biri bir qo'shadi. "W" hisobga hech narsa
qo'shmaydi va hisoblagichni birga oshiradi. Hisoblagich 10 bo'lishi
bilan to'xtaymiz va keyingi hodisalarni e'tiborsiz qoldiramiz. Javob
yakuniy hisob va hisoblagichdir.
"""


class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = 0
        counter = 0
        for e in events:
            if counter == 10:
                break
            if e == "W":
                counter += 1
            elif e in ("WD", "NB"):
                score += 1
            else:
                score += int(e)
            if counter == 10:
                break
        return [score, counter]
