class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        o={}
        for i in range(k):
            o[i+1]=0
        c=0
        for i in range(len(nums)-1,-1,-1):
            if nums[i]<=k and o[nums[i]]==0:
                o[nums[i]]=1
                c+=1
            if c==k:
                return len(nums)-i