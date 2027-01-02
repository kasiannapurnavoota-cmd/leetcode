class Solution:
    def capitalizeTitle(self, title: str) -> str:
        title=title.lower()
        a=list(title.split())
        res=[]
        for i in a:
            if len(i)>2:
                res.append(i[0].upper()+i[1:])
            else:
                res.append(i)
        
        r=""
        for i in res:
            r+=i+" "
        
        return r[:-1]