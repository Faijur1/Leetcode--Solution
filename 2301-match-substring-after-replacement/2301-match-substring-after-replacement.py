from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        # Map each character to the set of characters it can become
        allowed = defaultdict(set)
        for old_char, new_char in mappings:
            allowed[old_char].add(new_char)
            
        n, m = len(s), len(sub)
        
        # Check every valid substring window of length m in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                
                # Valid if characters already match or a direct mapping exists
                if s_char != sub_char and s_char not in allowed[sub_char]:
                    match = False
                    break
                    
            if match:
                return True
                
        return False