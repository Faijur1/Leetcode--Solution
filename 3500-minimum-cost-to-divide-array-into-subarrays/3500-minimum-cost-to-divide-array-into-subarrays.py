class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # Prefix sums (1-indexed)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
            
        total_cost = C[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                # Subarray is nums[j..i-1]
                # Contribution: P[i] * (C[i] - C[j]) + k * (total_cost - C[j])
                val = dp[j] + P[i] * (C[i] - C[j]) + k * (total_cost - C[j])
                if val < dp[i]:
                    dp[i] = val
                    
        return dp[n]