class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        l=set(list(range(1,2001)))
        
        s=sorted((l-set(arr)))
        return s[k-1]

        
        
        