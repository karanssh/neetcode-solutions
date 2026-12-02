class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return self.makeMap(s) == self.makeMap(t)

    def makeMap(self, s: str):
        res = {}
        for i in range(len(s)):
            if s[i] in res:
                res[s[i]] +=1
            else:
                res[s[i]] = 1
        return res