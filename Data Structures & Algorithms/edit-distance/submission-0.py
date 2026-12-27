class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if len(word1) < len(word2):
            word1, word2 = word2, word1
        size1, size2 = len(word1), len(word2)
        
        # min distance between word1[i:] and word2[j:]
        minDist = [size2 - j for j in range(size2 + 1)]
        
        for i in range(size1 - 1, -1, -1):
            diag = minDist[size2]
            minDist[size2] = size1 - i
            for j in range(size2 - 1, -1, -1):
                right, down = minDist[j + 1], minDist[j]
                if word1[i] == word2[j]:
                    minDist[j] = diag
                else:
                    minDist[j] = 1 + min(right, down, diag)
                diag = down

        return minDist[0]