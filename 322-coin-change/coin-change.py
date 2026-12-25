class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n=len(coins)
        if amount==0:
            return 0
        memo={}
        def dfs(remaining):
            if remaining==0:
                return 0
            if remaining<0:
                return float("inf")
            if remaining in memo:
                return memo[remaining]
            ans=float("inf")
            for coin in coins:
                ans=min(ans,1+dfs(remaining-coin))
                memo[remaining]=ans
            return memo[remaining]
        res=dfs(amount)
        if res!=float("inf"):
            return res
        else:
            return -1
        