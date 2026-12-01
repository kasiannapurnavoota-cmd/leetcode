class Solution:
    def largestGoodInteger(self, num: str) -> str:
        res=""
        for i in range(len(num)-2):
            a=num[i:i+3]
            if len(set(a))==1:
                if a>res:
                    res=a
        
        return res
        

