"""
3582. Generate Tag for Video Caption
https://leetcode.com/problems/generate-tag-for-video-caption/

Pattern: camelCase the caption words and prefix a hash
Time: O(n)  Space: O(n)
Turn a caption into a tag that starts with #, uses camelCase,
and is at most 100 characters. caption length ≤ 150.

EN:
Split the caption into words. If there are no words, return #.
Write the first word in lowercase, then write each later word
with its first letter uppercase and the rest lowercase. Prefix
the joined words with # and keep only the first 100 characters.

UZ:
Sarlavhani so'zlarga ajratamiz. So'z bo'lmasa, # qaytaramiz.
Birinchi so'zni kichik harflarda yozamiz, keyingi har bir
so'zning birinchi harfini katta, qolganini kichik qilamiz.
Birlashtirilgan so'zlar oldiga # qo'yamiz va faqat dastlabki
100 ta belgini saqlaymiz.
"""


class Solution:
    def generateTag(self, caption: str) -> str:
        words = caption.split()
        if not words:
            return "#"
        parts = [words[0].lower()]
        for w in words[1:]:
            parts.append(w[:1].upper() + w[1:].lower())
        tag = "#" + "".join(parts)
        return tag[:100]
