class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        r=[]
        c1,c2=0,0
        for i in nums1:
            if i in nums2:
                c1+=1
        for i in nums2:
            if i in nums1:
                c2+=1
        r.append(c1)
        r.append(c2)
        return r