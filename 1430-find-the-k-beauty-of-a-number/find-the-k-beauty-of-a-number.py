class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        n=str(num)
        c=0
        for i in range(len(n)+1-k):
            a=int(n[i:i+k])
            if a!=00 and num%a==0:
                c+=1
        return c