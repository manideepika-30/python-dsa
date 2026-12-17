class Solution(object):
    def nextGreaterElements(self, nums):
        stack = []
        res = [-1] * len(nums)

        for i in range(len(nums)*2):
            idx = i % len(nums)
            while stack and nums[idx]> nums[stack[-1]]:
                res[stack.pop()] = nums[idx]
            if i< len(nums): stack.append(i)
        return res