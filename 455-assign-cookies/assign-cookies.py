class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        n=len(g)
        m=len(s)
        # dp=[[0]*(m+1) for _ in range(n+1)]
        # for i in range(1,n+1):
        #     for j in range(1,m+1):
        #         if s[j-1]>=g[i-1]:
        #             dp[i][j]=max(dp[i-1][j],dp[i][j-1],1+dp[i-1][j-1])
        #         else:
        #             dp[i][j]=max(dp[i-1][j],dp[i][j-1])
        # return dp[n][m]
        l=0
        r=0
        while l<n and r<m:
            if g[l]>s[r]:
                r+=1
            else:
                l+=1
                r+=1
        return l

            