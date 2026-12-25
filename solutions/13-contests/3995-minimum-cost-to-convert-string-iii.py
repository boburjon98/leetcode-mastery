"""
3995. Minimum Cost to Convert String III
https://leetcode.com/problems/minimum-cost-to-convert-string-iii/

Pattern: Left-to-right DP over unused character positions
Time: O(n * r * L)  Space: O(n)
Each rule may rewrite a matching unused range. A position used by a
rule cannot be used again. Return the minimum cost to turn source
into target, or -1. n ≤ 5000, rules ≤ 200, pattern length ≤ 20.

EN:
Precompute each rule cost as its base cost plus the number of
wildcards. dp[i] is the cheapest way to finish the prefix before i.
From a reachable index, a position that already equals the target
can be left unused. A rule can start there only when its replacement
equals the target slice and its pattern matches source, with '*'
matching any letter. The cheapest transitions give the answer, or
-1 when the full length stays unreachable.

UZ:
Har bir qoida narxini asosiy narx va yulduzchalar soni yig'indisi
qilib oldindan hisoblaymiz. dp[i] i dan oldingi prefiksni tugatishning
eng arzon yo'lidir. Yetib borilgan indeksdan targetga allaqachon teng
pozitsiyani ishlatmasdan qoldirish mumkin. Qoida shu yerdan faqat
almashtirish target bo'lagiga teng va naqsh source ga mos kelganda
boshlanadi; '*' istalgan harfga mos keladi. Eng arzon o'tishlar
javobni beradi, to'liq uzunlik yetib bo'lmasa -1.
"""

class Solution:
    def minCost(
        self, source: str, target: str, rules: list[list[str]], costs: list[int]
    ) -> int:
        n = len(source)
        prepared = []
        for (pat, rep), base in zip(rules, costs):
            prepared.append((pat, rep, base + pat.count("*")))

        INF = 10**18
        dp = [INF] * (n + 1)
        dp[0] = 0
        for i in range(n):
            if dp[i] == INF:
                continue
            if source[i] == target[i] and dp[i] < dp[i + 1]:
                dp[i + 1] = dp[i]
            for pat, rep, cost in prepared:
                m = len(pat)
                if i + m > n:
                    continue
                if target[i:i + m] != rep:
                    continue
                ok = True
                for j in range(m):
                    if pat[j] != "*" and pat[j] != source[i + j]:
                        ok = False
                        break
                if ok and dp[i] + cost < dp[i + m]:
                    dp[i + m] = dp[i] + cost
        return -1 if dp[n] == INF else dp[n]
