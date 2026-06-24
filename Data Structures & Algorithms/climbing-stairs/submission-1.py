class Solution:
    def climbStairs(self, n: int) -> int:
        def dfs(i, dp):
            if i == n:
                return 1
            if i > n:
                return 0

            if dp[i] != -1:
                return dp[i]

            dp[i] = dfs(i + 1, dp) + dfs(i + 2, dp)
            return dp[i]

        dp = [-1] * (n + 1)
        return dfs(0, dp)