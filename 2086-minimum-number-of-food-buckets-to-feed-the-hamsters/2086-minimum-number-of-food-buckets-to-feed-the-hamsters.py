class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # Greedily try placing a bucket to the right (feeds i and potentially i + 2)
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  # Skip the bucket at i+1 and the fed hamster at i+2
                # Otherwise, try placing a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # Trapped on both sides
                else:
                    return -1
            else:
                i += 1
                
        return buckets