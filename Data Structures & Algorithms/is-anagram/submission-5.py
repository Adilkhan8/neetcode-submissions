class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        res = {}
        res2 = {}
        for ch in s:
            res[ch] = res.get(ch,0)+1
        for ch in t:
            if ch not in res:
                return False
            res2[ch] = res2.get(ch,0)+1
        if res == res2:
            return True    
        return False 