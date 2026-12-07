class Solution:
    def findLHS(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        mlen=0
        for i in d:
            if i+1 in d and d[i]+d[i+1]>mlen:
                mlen=d[i]+d[i+1]
        return mlen

        