class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d={}
        if len(s) != len(t):
            return False   
        for i in range(len(s)):
                p=s[i]
                w=t[i]
                if p in d:
                    if d[p] != w:
                      return False
                else:
                    if w in d.values():
                        return False   
                    d[p]=w
        return True