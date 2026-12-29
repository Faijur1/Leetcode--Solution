class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        # prereq[v] has bit u set if there is a directed edge u -> v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        # Handle the trivial case of no edges directly (O(n log n))
        if not edges:
            score.sort()
            return sum((i + 1) * s for i, s in enumerate(score))

        total_masks = 1 << n
        dp = [-1] * total_masks
        dp[0] = 0

        # Precompute node indices for lowest set bit
        bit_to_node = {1 << i: i for i in range(n)}
        full_mask = total_masks - 1

        for mask in range(total_masks):
            cur = dp[mask]
            if cur == -1:
                continue

            # 1-based position for the next node to be placed
            pos = bin(mask).count('1') + 1

            # Iterate only over nodes not yet in mask
            remaining = full_mask ^ mask
            while remaining:
                lsb = remaining & -remaining
                remaining ^= lsb
                v = bit_to_node[lsb]

                # Check if all prerequisites of v are satisfied
                if (mask & prereq[v]) == prereq[v]:
                    new_mask = mask | lsb
                    val = cur + pos * score[v]
                    if val > dp[new_mask]:
                        dp[new_mask] = val

        return dp[full_mask]