class Solution:
    def greatestLetter(self, s: str) -> str:
        x=list(set(s))
        x.sort(reverse=True)
        for i in x:
            if i.lower() in s and i.upper() in s:
                return i.upper()
        return ""
        