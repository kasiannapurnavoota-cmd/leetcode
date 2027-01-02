class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        a=[]
        for i in nums:
            if len(a)>0 and a[-1]!=i:
                a.append(i)
            elif len(a)==0:
                a.append(i)
        h,v=0,0
        for i in range(1,len(a)-1):
            if a[i]>a[i-1] and a[i]>a[i+1]:
                h+=1
            if a[i]<a[i-1] and a[i]<a[i+1]:
                v+=1
        return h+v