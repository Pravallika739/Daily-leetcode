class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        k=n^(n>>1)
        if k&k+1==0:
            return True
        return False        

        