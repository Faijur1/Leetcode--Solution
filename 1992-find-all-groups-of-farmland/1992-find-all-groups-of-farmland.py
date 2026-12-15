class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m, n = len(land), len(land[0])
        result = []

        for r in range(m):
            for c in range(n):
                # Check if (r, c) is the top-left corner of a farmland group
                if land[r][c] == 1:
                    if (r == 0 or land[r - 1][c] == 0) and (c == 0 or land[r][c - 1] == 0):
                        # Find the bottom boundary (r2)
                        r2 = r
                        while r2 + 1 < m and land[r2 + 1][c] == 1:
                            r2 += 1
                            
                        # Find the right boundary (c2)
                        c2 = c
                        while c2 + 1 < n and land[r][c2 + 1] == 1:
                            c2 += 1
                            
                        result.append([r, c, r2, c2])

        return result