class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        
        while x<=100:
            if x==100:
                return 100
            if x<70:
                if t-fastRate>=0:
                    t-=fastRate
                else :
                    return x

                
            else:
                if t-slowRate>=0:
                    t-=slowRate
                else:
                    return x
            
            x+=1
