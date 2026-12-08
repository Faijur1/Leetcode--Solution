class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        
        min_diff = float('inf')
        min_idx = 0
        
        for i, num in enumerate(nums):
            prefix_sum += num
            left_avg = prefix_sum // (i + 1)
            
            right_count = n - i - 1
            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total_sum - prefix_sum) // right_count
                
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                min_idx = i
                
        return min_idx