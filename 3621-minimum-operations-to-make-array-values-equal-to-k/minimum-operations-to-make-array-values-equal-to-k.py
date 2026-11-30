class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        nums=list(set(nums))
        
        c=0
        if min(nums)<k:
            return -1
        """for i in range(len(nums)):
            if nums[i]>k:
                c+=1
        return c"""
        return len({x for x in nums if x>k})
        