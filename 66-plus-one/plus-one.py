class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        k="".join(map(str, digits))
        k=int(k)+1
        
        return list(map(int,str(k)))
       
        