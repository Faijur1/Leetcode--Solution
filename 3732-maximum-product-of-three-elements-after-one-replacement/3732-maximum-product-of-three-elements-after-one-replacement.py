class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max1 = 0
        max2 = 0
        
        for x in nums:
            abs_x = abs(x)
            if abs_x >= max1:
                max2 = max1
                max1 = abs_x
            elif abs_x > max2:
                max2 = abs_x
                
        return max1 * max2 * 100000