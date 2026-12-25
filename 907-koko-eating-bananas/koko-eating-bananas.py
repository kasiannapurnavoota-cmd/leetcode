


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def ispossible(mid: int) -> bool:
            s=0
            for i in range(len(piles)):
                if piles[i]%mid==0:
                    s+=piles[i]//mid
                else:
                    s+=(piles[i]//mid)+1
            return s<=h
        low=1
        high=max(piles)
        ans=high
        while low<=high:
            mid=(high+low)//2
            if ispossible(mid):
                high=mid-1
                ans=mid
            else:
                low=mid+1
        return ans