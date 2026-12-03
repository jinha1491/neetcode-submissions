class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left=0 
        count1={}
        count2={}
        for ch in s1:
            count2[ch]=count2.get(ch, 0)+1 
        for right in range(len(s2)):
            count1[s2[right]]=count1.get(s2[right], 0)+1
            if right - left + 1 > len(s1):
                count1[s2[left]]-=1
                if count1[s2[left]] ==0:
                    del count1[s2[left]]
                left+=1
        
            if count1==count2:
                return True
        return False
        
        
        

            