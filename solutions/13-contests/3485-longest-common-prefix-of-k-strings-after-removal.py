"""
3485. Longest Common Prefix of K Strings After Removal
https://leetcode.com/problems/longest-common-prefix-of-k-strings-after-removal/

Pattern: Trie counts with a depth heap after each removal
Time: O(S log S)  Space: O(S)
After removing words[i], answer the longest prefix shared by
any k of the remaining strings, or 0 if fewer than k remain.
S is the total length of all words. n ≤ 1e5, S ≤ 1e5.

EN:
Insert every word into a trie and count how many words pass
through each node. A depth is usable when at least one node
of that depth is shared by k or more words. A max-heap of
those depths gives the current best prefix length. To answer
index i, subtract word i from every node on its path, drop
any depth whose last usable node just fell below k, read the
heap maximum, then restore the path.

UZ:
Har bir so'zni trie ga joylab, har bir tugundan nechta so'z
o'tishini sanaymiz. Chuqurlik, shu chuqurlikdagi kamida bitta
tugun k yoki undan ko'p so'zda uchrasa, yaroqli bo'ladi. Shu
chuqurliklarning max-heap i joriy eng yaxshi prefiks uzunligini
beradi. i indeks javobi uchun so'z i ni yo'lidagi har bir
tugundan ayiramiz, oxirgi yaroqli tuguni k dan pastga tushgan
chuqurlikni olib tashlaymiz, heap maksimumini o'qiymiz, keyin
yo'lni tiklaymiz.
"""

from typing import List


class Solution:
    def longestCommonPrefix(self, words: List[str], k: int) -> List[int]:
        import heapq

        n = len(words)
        if n - 1 < k:
            return [0] * n

        nxt = [{}]
        cnt = [0]
        depth = [0]
        paths = []
        for w in words:
            node = 0
            path = [0]
            cnt[0] += 1
            for ch in w:
                mp = nxt[node]
                child = mp.get(ch)
                if child is None:
                    child = len(cnt)
                    mp[ch] = child
                    nxt.append({})
                    cnt.append(0)
                    depth.append(depth[node] + 1)
                node = child
                cnt[node] += 1
                path.append(node)
            paths.append(path)

        freq = [0] * (max(depth) + 1)
        heap = []
        for node, c in enumerate(cnt):
            if c >= k:
                d = depth[node]
                if freq[d] == 0:
                    heapq.heappush(heap, -d)
                freq[d] += 1

        def current_max():
            while heap and freq[-heap[0]] == 0:
                heapq.heappop(heap)
            return -heap[0] if heap else 0

        ans = [0] * n
        for i, path in enumerate(paths):
            for node in path:
                cnt[node] -= 1
                if cnt[node] == k - 1:
                    freq[depth[node]] -= 1
            ans[i] = current_max()
            for node in path:
                if cnt[node] == k - 1:
                    d = depth[node]
                    if freq[d] == 0:
                        heapq.heappush(heap, -d)
                    freq[d] += 1
                cnt[node] += 1
        return ans
