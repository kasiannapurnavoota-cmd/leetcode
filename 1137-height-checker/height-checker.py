class Solution(object):
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        c=0
        h=sorted(heights)
        for i in range(len(h)):
            if heights[i]!=h[i]:
                c+=1
        return c