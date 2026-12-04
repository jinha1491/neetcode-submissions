class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left=0 
        countT={}
        countS={}
        have=0
        res=[-1,-1]
        resLen=float("inf")

        
        for c in t:
            countT[c]=countT.get(c,0)+1
        need=len(countT)
        for right in range(len(s)):
            countS[s[right]]=countS.get(s[right], 0) +1
       
            if s[right] in countT and countT[s[right]] == countS[s[right]]:
                have+=1
            while need==have:
                if right-left+1<resLen:
                    res=[left,right]
                    resLen=right-left+1 
                countS[s[left]]-=1
                if s[left] in countT and countS[s[left]] < countT[s[left]]:
                    have-=1
                left+=1
                
        if resLen==float("inf"):
            return ""
        return s[res[0]:res[1]+1]


            
            

