class Solution:
    def minEatingSpeed(self, piles: list[int], hr: int) -> int:
        l=1
        h=max(piles)
        while (l<=h):
            mid =(l+h) // 2
            total=0
            for i in piles:
                total+=math.ceil(i / mid)
            if total<=hr:
                h=mid-1
            else:
                l=mid+1
        return l         

