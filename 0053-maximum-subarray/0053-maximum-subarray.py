class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        msum=float('-inf')
        csum=0
        for i in range(len(nums)):
            csum+=nums[i]
            if csum>msum:
                msum=csum
            if csum<0:
                csum=0
        return msum            

        