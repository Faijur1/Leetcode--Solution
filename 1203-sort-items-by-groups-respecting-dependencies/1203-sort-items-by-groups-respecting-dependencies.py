from collections import deque, defaultdict

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        # 1. Assign unique group IDs to items with group[i] == -1
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Initialize graphs for both items and groups
        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                # Item-level dependency
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                # Group-level dependency (only across distinct groups)
                if group[prev] != group[curr]:
                    group_adj[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's Topological Sort
        def topological_sort(nodes_count, adj, indegree):
            queue = deque([i for i in range(nodes_count) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in adj[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == nodes_count else []

        # 3. Sort items and groups independently
        item_order = topological_sort(n, item_adj, item_indegree)
        if not item_order:
            return []

        group_order = topological_sort(group_id, group_adj, group_indegree)
        if not group_order:
            return []

        # 4. Group sorted items together while preserving their relative topological order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        # Assemble final answer in valid group order
        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result