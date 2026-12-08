class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c=0
        cand=0
        for i in nums:
            if c==0:
                cand = i
                c+=1
            elif cand == i:
                c+=1
            else:
                c-=1
        return cand                

        