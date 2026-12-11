class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m, n = len(s), len(t)
        if m > n:
            return False

        # pref[i] = earliest index in t where s[:i+1] finishes matching
        pref = [n] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                pref[i] = j
                j += 1
            else:
                break

        # If s is already a subsequence of t (0 replacements needed)
        if pref[m - 1] < n:
            return True

        # suff[i] = latest index in t where s[i:] starts matching
        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # Try replacing s[i] with any single character between left_bound and right_bound in t
        for i in range(m):
            left_bound = pref[i - 1] if i > 0 else -1
            right_bound = suff[i + 1] if i + 1 < m else n
            if left_bound + 1 < right_bound:
                return True

        return False