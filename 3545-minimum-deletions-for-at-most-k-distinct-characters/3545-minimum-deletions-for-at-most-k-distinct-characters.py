from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # Count frequency of each character and sort in ascending order
        freqs = sorted(Counter(s).values())
        
        # If we already have at most k distinct characters, 0 deletions needed
        if len(freqs) <= k:
            return 0
        
        # Delete all occurrences of the (len(freqs) - k) least frequent characters
        return sum(freqs[:len(freqs) - k])