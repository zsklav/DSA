class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1count=[0]*26
        s2count=[0]*26
        if len(s1)>len(s2):
            return False
        n=len(s1)
        for i in range(n):
            s1count[ord(s1[i])-ord('a')]+=1
        # print(s1count)
        for i in range(n):
            s2count[ord(s2[i])-ord("a")]+=1
        # now we need to check the first window
        if s1count==s2count:
            return True
        # now check for other window sizes 
        left=0
        for right in range(n,len(s2)):
            s2count[ord(s2[right])-ord("a")]+=1
            s2count[ord(s2[left])-ord("a")]-=1
            if s1count==s2count:
                return True
            left+=1
        return False
