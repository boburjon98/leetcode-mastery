"""
3899. Angles of a Triangle
https://leetcode.com/problems/angles-of-a-triangle/

Pattern: Law of cosines after the triangle inequality
Time: O(1)  Space: O(1)
Return the three interior angles in degrees, sorted, or an empty
list when the side lengths cannot form a triangle with positive area.

EN:
Reject the sides when any two do not strictly exceed the third.
Otherwise the angle opposite a side x between sides y and z has
cosine (y^2 + z^2 - x^2) / (2yz). Clamp that cosine into [-1, 1],
convert the arccosine to degrees, and sort the three angles.

UZ:
Ikkita tomon uchinchisidan qat'iy katta bo'lmasa, tomonlarni rad
etamiz. Aks holda y va z tomonlar orasidagi, x ga qarama-qarshi
burchakning kosinusi (y^2 + z^2 - x^2) / (2yz) ga teng. Shu
kosinusni [-1, 1] oralig'iga qisamiz, arkkosinusni gradusga
aylantiramiz va uchta burchakni tartiblaymiz.
"""

class Solution:
    def internalAngles(self, sides: list[int]) -> list[float]:
        import math
        a, b, c = sides
        if a + b <= c or a + c <= b or b + c <= a:
            return []

        def ang(x, y, z):
            # angle opposite side x
            cosv = (y * y + z * z - x * x) / (2 * y * z)
            cosv = max(-1.0, min(1.0, cosv))
            return math.degrees(math.acos(cosv))

        return sorted([ang(a, b, c), ang(b, a, c), ang(c, a, b)])
