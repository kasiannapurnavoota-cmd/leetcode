class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        f={}
        for i in range(len(nums)):
            if nums[i] in f:
                f[nums[i]].append(i)
            else:
                f[nums[i]]=[i]
        mf=0
        ans=1000000
        for i in f:
            if len(f[i])>mf:
                mf=len(f[i])
        for i in f:
            if len(f[i])==mf and f[i][-1]-f[i][0]+1<ans:
                ans=f[i][-1]-f[i][0]+1
        return ans
