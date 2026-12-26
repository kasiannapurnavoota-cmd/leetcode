class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=[]
        s=set(bulbs)
        for i in s:
            if (bulbs.count(i))%2!=0:
                a.append(i)
        if a:
            return sorted(a)
        return []