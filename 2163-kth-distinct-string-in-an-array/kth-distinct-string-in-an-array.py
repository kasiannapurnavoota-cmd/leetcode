class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        a=[]
        
        for i in arr:
            if arr.count(i)==1 and i not in a:
                a.append(i)
        if k>len(a):
            return ""
        return a[k-1]