class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0
            
            state = (i, j, diff)
            if state in memo:
                return memo[state]
            
            res = False
            
            # Case 1: s1[i] is a digit -> try parsing 1, 2, or 3 consecutive digits
            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        res = True
                        break
                    k += 1
                    
            # Case 2: s2[j] is a digit -> try parsing 1, 2, or 3 consecutive digits
            elif j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        res = True
                        break
                    k += 1
                    
            # Case 3: No digits at current pointers -> compare or consume offset
            elif diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)
            elif diff > 0:
                # s1 is ahead; s2 must consume a letter to reduce the gap
                if j < m:
                    res = dfs(i, j + 1, diff - 1)
            else:
                # s2 is ahead; s1 must consume a letter to reduce the gap
                if i < n:
                    res = dfs(i + 1, j, diff + 1)
            
            memo[state] = res
            return res

        return dfs(0, 0, 0)