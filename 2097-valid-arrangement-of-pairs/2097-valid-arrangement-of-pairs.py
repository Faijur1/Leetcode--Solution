from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        adj = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)
        
        # Build directed graph and record degrees
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1
            
        # Determine starting node (default to the first pair's start for circuits)
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break
                
        # Iterative Hierholzer's Algorithm
        stack = [start_node]
        path = []
        
        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())
                
        # Reverse the path to get forward order and reconstruct pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]