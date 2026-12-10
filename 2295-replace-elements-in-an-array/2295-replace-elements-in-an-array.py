class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        # Map each distinct number to its current index in nums
        val_to_idx = {num: i for i, num in enumerate(nums)}
        
        for old_val, new_val in operations:
            # Find the index of the value to be replaced
            idx = val_to_idx.pop(old_val)
            
            # Update the array and record the new value's index
            nums[idx] = new_val
            val_to_idx[new_val] = idx
            
        return nums