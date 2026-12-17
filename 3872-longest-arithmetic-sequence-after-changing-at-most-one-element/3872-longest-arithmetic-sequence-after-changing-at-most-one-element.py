class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n

        # left[i]: length of longest arithmetic subarray ending at i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest arithmetic subarray starting at i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Baseline: longest arithmetic subarray without replacing anything
        ans = max(left)

        for i in range(n):
            # Option 1: Extend the left subarray by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Option 2: Extend the right subarray by replacing nums[i]
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Option 3: Bridge left and right subarrays if (nums[i+1] - nums[i-1]) is even
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    left_len = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                    right_len = right[i + 1] if (i <= n - 3 and nums[i + 2] - nums[i + 1] == d) else 1
                    ans = max(ans, left_len + 1 + right_len)

        return ans