class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        def sum_subarray_max():
            stack = []
            total = 0
            # Iterate through n to flush remaining elements from the stack
            for right in range(n + 1):
                while stack and (right == n or nums[stack[-1]] <= nums[right]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(right)
            return total

        def sum_subarray_min():
            stack = []
            total = 0
            # Iterate through n to flush remaining elements from the stack
            for right in range(n + 1):
                while stack and (right == n or nums[stack[-1]] >= nums[right]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(right)
            return total

        return sum_subarray_max() - sum_subarray_min()