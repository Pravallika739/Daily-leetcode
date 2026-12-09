class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        res=[]
        l=0
        h=len(nums)-1
        ans1=-1
        while(l<=h):
            mid=(l+h) // 2
            if nums[mid] == target:
                ans1=mid
                h=mid-1
            elif nums[mid]>target:
                h=mid-1
            else:
                l=mid+1
        l=0
        h=len(nums)-1
        ans2=-1
        while(l<=h):
            mid=(l+h) // 2
            if nums[mid] == target:
                ans2=mid
                l=mid+1
            elif nums[mid]>target:
                h=mid-1
            else:
                l=mid+1 
        res.append(ans1)
        res.append(ans2)
        return res                       

        