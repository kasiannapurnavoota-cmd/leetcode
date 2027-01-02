class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        c=0
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        s=set(nums)
        for i in s:
            if d[i]%k==0:
                c+=(i*d[i])
        return c