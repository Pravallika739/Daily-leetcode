class Solution:
    def canJump(self, nums: list[int]) -> bool:
        #if len(nums)==1:
            #return True
        maxd=0
        for i in range(len(nums)):
            
            if i>maxd:
               return False
            maxd=max(i+nums[i],maxd)   
        return True         
        