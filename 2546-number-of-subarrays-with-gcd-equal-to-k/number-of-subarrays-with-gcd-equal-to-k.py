class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        res=0
        for i in range(len(nums)):
            pgcd=nums[i]
            for j in range(i,len(nums)):
                cgcd=math.gcd(nums[j],pgcd)
                pgcd=cgcd
                if cgcd==k:
                    res+=1
        return res
        