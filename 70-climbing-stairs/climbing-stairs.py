class Solution:
    def climbStairs(self, n: int) -> int:
        # def f(n):
        #     if n<=1:
        #         return 1
        #     left=f(n-1)
        #     right=f(n-2)
        #     return left+right
        # return f(n)
        # dp=[-1]*(n+1)
        # def f(n,dp):
        #     if n<=1:
        #         return 1
        #     if dp[n]!=-1:
        #         return dp[n]
        #     left=f(n-1,dp)
        #     right=f(n-2,dp)
        #     dp[n]=left+right
        #     return dp[n]
        # return f(n,dp)
        prev2=1
        prev1=1
        for i in range(2,n+1):
            curr=prev1+prev2
            prev2=prev1
            prev1=curr
        return prev1
