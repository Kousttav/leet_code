class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i not in l and i.isdigit():
                l.append(i)
        l.sort()
        if len(l)>1:
            return int(l[-2])
        else:
            return -1
                
        