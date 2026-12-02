class Solution:
    def reverseWords(self, s: str) -> str:
        res=""
        k=""
        for i in range(len(s)):
            
            
            if s[i]==" ":
                res+=k[::-1]+" "
                k=""
            else:
                k=k+s[i]
        return res+k[::-1]