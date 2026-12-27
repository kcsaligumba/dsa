class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        cache = [0] * (n + 1)
        cache[n] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n):
                if s[i] == t[j]:
                    cache[j] += cache[j + 1]
        
        return cache[0]