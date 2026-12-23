class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}  # Stores the most recent index of each character
        total_appeal = 0
        n = len(s)
        
        for i, ch in enumerate(s):
            # Previous occurrence of ch, or -1 if it hasn't appeared before
            prev = last.get(ch, -1)
            
            # Choices for start index: (prev, i] -> i - prev
            # Choices for end index:   [i, n)    -> n - i
            total_appeal += (i - prev) * (n - i)
            
            # Update the last seen index of ch
            last[ch] = i
            
        return total_appeal