class Solution:
    def countPoints(self, rings: str) -> int:
        d={}
        for i in range(1,len(rings),2):
            if int(rings[i]) in d:
                d[int(rings[i])].append(rings[i-1])
            else:
                d[int(rings[i])]=[rings[i-1]]
        c=0
        for i in d:
            if "B" in d[i] and "G" in d[i] and "R" in d[i]:
                c+=1
        return c        
