class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count_regular(g):
            m, n = len(g), len(g[0])
            # Create a copy to store max pyramid heights
            dp = [row[:] for row in g]
            total = 0
            
            # Iterate bottom-up, excluding the last row and outer columns
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        # A height of H yields H - 1 valid pyramids (height >= 2)
                        total += dp[r][c] - 1
            return total

        # Count upright pyramids + inverse pyramids (upright on reversed grid)
        return count_regular(grid) + count_regular(grid[::-1])