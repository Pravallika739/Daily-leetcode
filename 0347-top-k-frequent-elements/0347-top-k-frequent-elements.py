class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        res=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        while(k>0):
            freq=(-inf)
            cn=0
            for i in d:
                if d[i]>freq:
                    freq=d[i]
                    cn = i
            res.append(cn)
            d[cn]=0
            k-=1        
        return res

        