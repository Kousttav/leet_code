class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        
        for i,v in d.items():
            if v==1 and k==1:
                return i
            elif v==1 and k>1:
                k-=1
            else:
                continue
        return ""
        