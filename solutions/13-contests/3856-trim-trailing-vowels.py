"""
3856. Trim Trailing Vowels
https://leetcode.com/problems/trim-trailing-vowels/

Pattern: Scan from the end and drop trailing vowels
Time: O(n)  Space: O(n)
Remove every trailing vowel from a lowercase string. n ≤ 100.

EN:
Start at the end of the string and move left while the current
character is a vowel. Return the prefix that ends just before
those trailing vowels.

UZ:
Satr oxiridan boshlab, joriy belgi unli bo'lguncha chapga
yuramiz. Shu oxirgi unlilardan oldin tugaydigan prefiksni
qaytaramiz.
"""


class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        vowels = set("aeiou")
        i = len(s)
        while i > 0 and s[i - 1] in vowels:
            i -= 1
        return s[:i]
