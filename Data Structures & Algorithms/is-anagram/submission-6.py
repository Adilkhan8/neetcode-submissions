class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        res1 = {}
        res2 = {}
        for ch in s:
            res1[ch] = res1.get(ch,0)+1
        for ch in t:
            res2[ch]= res2.get(ch,0)+1

        if res1 == res2:
            return True
        return False