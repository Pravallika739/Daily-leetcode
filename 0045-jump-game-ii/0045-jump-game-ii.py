class Solution:
    def jump(self, nums: list[int]) -> int:
        maxd=0
        l=0
        r=0
        jump=0
        for i in range(len(nums)):
            if r<len(nums)-1:
                for i in range(l,r+1):
                    maxd=max(i+nums[i],maxd)
                l=r+1
                r=maxd
                jump+=1
        return jump
        