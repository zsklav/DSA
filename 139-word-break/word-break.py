class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n=len(s)
        worddict=set(wordDict)
        # memo={}
        # def part(i):
        #     if i==n:
        #         return True
        #     if i in memo:
        #         return memo[i]
        #     for j in range(i+1,n+1):
        #         if s[i:j] in worddict and part(j):
        #             memo[i]=True
        #             return True
        #     memo[i]=False
        #     return False
        # return part(0)
        dp=[False]*(n+1)
        dp[n]=True
        for i in range(n-1,-1,-1):
            for j in range(i+1,n+1):
                if s[i:j] in worddict and dp[j]:
                    dp[i]=True
                    break
        return dp[0]