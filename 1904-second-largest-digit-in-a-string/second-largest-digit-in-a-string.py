class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i>='0' and i<='9' :
                a.append(i)
        a=list(set(a))
        a.sort()
        if len(a)<=1:
            return -1
        else:
            return int(a[-2])