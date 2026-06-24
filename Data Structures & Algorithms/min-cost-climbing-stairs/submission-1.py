class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        def dfs(i, dp):
            if i >= len(cost):
                return 0

            if dp[i] != -1:
                return dp[i]
            
            dp[i] = cost[i] + min(dfs(i+1, dp), dfs(i+2, dp))
            return dp[i]
        
        dp = [-1] * (len(cost) + 1)
        return min(dfs(0, dp), dfs(1, dp))