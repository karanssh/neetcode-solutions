class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = 0
        r = 0
        res = []
        sign = 1

        while l < len(word1) or r < len(word2):
            if sign > 0:
                if l < len(word1):
                    res.append(word1[l])
                    l += 1
                sign *= -1
            else:
                if r < len(word2):
                    res.append(word2[r])
                    r += 1
                sign *= -1

        return "".join(res)