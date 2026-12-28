class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark ranges illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Build the coverage array and greedily cover unlit positions
        coverage = 0
        is_lit = [False] * n
        for i in range(n):
            coverage += diff[i]
            if coverage > 0:
                is_lit[i] = True

        added = 0
        i = 0
        while i < n:
            if not is_lit[i]:
                added += 1
                i += 3
            else:
                i += 1

        return added