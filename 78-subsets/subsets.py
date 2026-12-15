class Solution(object):
    def subsets(self, nums):

        res = []
        def backtrack(nums,path):
            res.append(path)

            for i in range(len(nums)):
                backtrack(nums[i+1:], path + [nums[i]])

        backtrack(nums, [])

        return res