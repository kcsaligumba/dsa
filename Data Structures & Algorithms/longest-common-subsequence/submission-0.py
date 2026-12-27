class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        if m < n:
            m, n = n, m
            text1, text2 = text2, text1
        lcs = [0 for _ in range(n + 1)]

        for i in range(m - 1, -1, -1):
            diag = 0
            for j in range(n - 1, -1, -1):
                right, below = lcs[j + 1], lcs[j]
                if text1[i] == text2[j]:
                    lcs[j] = 1 + diag
                else:
                    lcs[j] = max(below, right)
                diag = below
        
        return lcs[0]