class Solution:
    def wordPattern(self, pat: str, s: str) -> bool:
        d={}
        wl=s.split()
        if len(pat) != len(wl):
            return False   
        for i in range(len(pat)):
                p=pat[i]
                w=wl[i]
                if p in d:
                    if d[p] != w:
                      return False
                else:
                    if w in d.values():
                        return False   
                    d[p]=w
        return True