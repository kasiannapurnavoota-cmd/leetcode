class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums=list(set(nums))
        for i in nums:
            i=str(i)
            r=i[::-1]
            r=r.lstrip("0")
            if int(r) not in nums:
                return int(i)
        return -1
